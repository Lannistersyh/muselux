#!/usr/bin/env node
'use strict';

// Dependency-free behavior checks. This intentionally models only the DOM APIs
// used by main.js; it does not test browser layout, CSS, or assistive technology.
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const crypto = require('node:crypto');
const assert = require('node:assert/strict');

const root = path.resolve(__dirname, '..');
const sourcePaths = ['assets/js/data.js', 'assets/js/render.js', 'assets/js/main.js'];
const sources = sourcePaths.map(file => fs.readFileSync(path.join(root, file), 'utf8'));
const content = JSON.parse(fs.readFileSync(path.join(root, 'tools/content.json'), 'utf8'));
const catalog = content.items.concat(
  ...['bagYears', 'necklaceYears', 'jewelryYears'].map(key =>
    (content[key] || []).flatMap(year => year.entries))
);
const styleConfig = JSON.parse(fs.readFileSync(path.join(root, 'tools/womens_styles.json'), 'utf8'));
const expectedRecords = content.brands.length + catalog.length + content.articles.length + styleConfig.styles.length;
const checks = [];
const fixturePaths = new Set();
const digest = file => crypto.createHash('sha256').update(fs.readFileSync(path.join(root, file))).digest('hex');

function check(condition, label) {
  assert.ok(condition, label);
  checks.push(label);
}

function decode(value) {
  return value.replace(/&(?:amp|quot|apos|lt|gt|#39|#x27);/g, entity => ({
    '&amp;': '&', '&quot;': '"', '&apos;': "'", '&lt;': '<', '&gt;': '>',
    '&#39;': "'", '&#x27;': "'"
  })[entity]);
}

class Element {
  constructor(tagName, attributes = {}, owner = null) {
    this.tagName = tagName.toLowerCase();
    this.attributes = attributes;
    this.ownerDocument = owner;
    this.children = [];
    this.events = {};
    this.style = {};
    this.hidden = Object.hasOwn(attributes, 'hidden');
    this.disabled = Object.hasOwn(attributes, 'disabled');
    this.value = attributes.value || '';
    this.textContent = '';
    this.dataset = Object.fromEntries(Object.entries(attributes)
      .filter(([key]) => key.startsWith('data-'))
      .map(([key, value]) => [key.slice(5).replace(/-([a-z])/g, (_, c) => c.toUpperCase()), value]));
    this.classList = {
      contains: name => (this.attributes.class || '').split(/\s+/).includes(name),
      toggle: (name, force) => {
        const set = new Set((this.attributes.class || '').split(/\s+/).filter(Boolean));
        const on = force === undefined ? !set.has(name) : force;
        if (on) set.add(name); else set.delete(name);
        this.attributes.class = [...set].join(' ');
        return on;
      },
      add: name => this.classList.toggle(name, true),
      remove: name => this.classList.toggle(name, false)
    };
  }
  setAttribute(name, value) { this.attributes[name] = String(value); }
  getAttribute(name) { return this.attributes[name] ?? null; }
  addEventListener(name, listener) { this.events[name] = listener; }
  matches(selector) {
    if (selector.startsWith('#')) return this.attributes.id === selector.slice(1);
    if (selector.startsWith('.')) return this.classList.contains(selector.slice(1));
    if (/^\[[\w-]+\]$/.test(selector)) return Object.hasOwn(this.attributes, selector.slice(1, -1));
    return this.tagName === selector;
  }
  querySelectorAll(selector) {
    const matches = [];
    for (const child of this.children) {
      if (child.matches(selector)) matches.push(child);
      matches.push(...child.querySelectorAll(selector));
    }
    return matches;
  }
  querySelector(selector) { return this.querySelectorAll(selector)[0] || null; }
  closest(selector) { return this.matches(selector) ? this : this.parentElement?.closest(selector) || null; }
  focus() { this.ownerDocument.activeElement = this; }
  scrollIntoView() { this.scrolledIntoView = true; }
  get innerHTML() { return this.html || ''; }
  set innerHTML(html) {
    this.html = html;
    this.children = parse(html, this.ownerDocument).children;
    this.children.forEach(child => { child.parentElement = this; });
  }
}

function parse(html, owner) {
  const wrapper = new Element('fixture-root', {}, owner);
  const stack = [wrapper];
  const voidTags = new Set(['area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'param', 'source', 'track', 'wbr']);
  // Fixtures come from our generated HTML. This is not a general HTML parser.
  for (const token of html.matchAll(/<!--[^]*?-->|<![^>]*>|<\/?([a-z][\w:-]*)\b([^>]*?)>/gi)) {
    if (!token[1]) continue;
    const tag = token[1].toLowerCase();
    if (token[0].startsWith('</')) {
      const index = stack.findLastIndex(element => element.tagName === tag);
      if (index > 0) stack.length = index;
      continue;
    }
    const attributes = {};
    for (const attr of token[2].matchAll(/([\w:-]+)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'=<>`]+)))?/g)) {
      attributes[attr[1]] = decode(attr[2] ?? attr[3] ?? attr[4] ?? '');
    }
    const element = new Element(tag, attributes, owner);
    const parent = stack[stack.length - 1];
    element.parentElement = parent;
    parent.children.push(element);
    if (!voidTags.has(tag) && !token[0].endsWith('/>')) stack.push(element);
  }
  for (const select of wrapper.querySelectorAll('select')) {
    const options = select.querySelectorAll('option');
    select.value = (options.find(option => Object.hasOwn(option.attributes, 'selected')) || options[0])?.value || '';
  }
  return wrapper;
}

async function fixture(file, href, baseURI) {
  fixturePaths.add(file);
  const html = fs.readFileSync(path.join(root, file), 'utf8');
  const document = { events: {}, activeElement: null, baseURI };
  const dom = parse(html, document);
  document.querySelector = selector => dom.querySelector(selector);
  document.querySelectorAll = selector => dom.querySelectorAll(selector);
  document.addEventListener = (event, listener) => { document.events[event] = listener; };
  document.body = dom.querySelector('body');
  document.documentElement = dom.querySelector('html');
  assert.ok(document.body && document.documentElement, file + ': valid HTML fixture');
  let url = new URL(href || 'https://muselux.test/' + file);
  const location = { get href() { return url.href; }, get search() { return url.search; }, get hash() { return url.hash; } };
  const window = {
    events: {}, innerWidth: 375, scrollY: 0,
    matchMedia: () => ({ matches: true }),
    addEventListener(event, listener) { this.events[event] = listener; },
    scrollTo() {}
  };
  const context = vm.createContext({
    window, document, location,
    history: { replaceState(state, title, value) { url = new URL(value, url); } },
    URL, URLSearchParams, Blob, Response, DecompressionStream, atob, Uint8Array,
    requestAnimationFrame: callback => callback()
  });
  sources.forEach((source, index) => vm.runInContext(index === 0 && file.startsWith('zh/') ? fs.readFileSync(path.join(root, 'assets/js/data.zh.js'), 'utf8') : source, context, { filename: sourcePaths[index] }));
  await window.MUSELUX_READY;
  await Promise.resolve();
  return {
    window, document, location,
    get(selector) {
      const found = document.querySelector(selector);
      assert.ok(found, file + ': required element ' + selector);
      return found;
    }
  };
}

async function run() {
  let site = await fixture('search.html');
  const data = site.window.MUSELUX_DATA;
  check(data.brands.length === content.brands.length, 'Decoded brand count matches canonical content');
  check(data.items.length === catalog.length, 'Decoded product count includes all annual selections');
  check(data.styles.length === styleConfig.styles.length, 'Decoded style guides match the video-grounded source');
  const classics = data.items.filter(item => !item.styleEdit && !item.annualEdit);
  check(classics.length === 28 && classics.every(item => {
    const markup = site.window.MuseLuxRender.result({ kind: 'item', value: item });
    return item.archiveImage && markup.includes(item.archiveImage) && !markup.includes('assets/img/' + item.id + '.svg');
  }), 'All classic designs use their own photographic search thumbnails offline');
  check(site.get('#search-count').textContent === `${expectedRecords} results`, 'Global search includes every brand, product and article');
  check(site.get('#search-results').querySelectorAll('a').length === Math.min(8, expectedRecords), 'First search page renders eight results');
  for (const query of ['罗意威', '缪缪', '施华洛世奇', 'FRGMT', '阿迪达斯', 'Birkin', '摩奈', '克罗心']) {
    site.get('#search-query').value = query;
    site.get('#search-query').events.input();
    check(site.get('#search-count').textContent !== '0 results', 'Search lookup: ' + query);
  }
  site.get('#search-query').value = '<img src=x onerror=alert(1)>';
  site.get('#search-query').events.input();
  check(!site.get('#search-results').innerHTML.includes('onerror'), 'Search query HTML remains inert');

  const cartierNecklaces = catalog.filter(item => item.brand === 'cartier' && item.category === 'necklace');
  site = await fixture('search.html', 'https://muselux.test/search.html?type=item&cat=necklace&q=cartier');
  check(site.get('#search-count').textContent.endsWith(`${cartierNecklaces.length} results`), 'URL query, type and category filters combine');
  const fragmentItems = catalog.filter(item => (item.collaboratorBrands || []).includes('fragment-design'));
  site = await fixture('search.html', 'file:///tmp/muselux/search.html?q=FRGMT&type=item');
  check(site.get('#search-count').textContent.endsWith(`${fragmentItems.length} results`), 'Offline file URL searches collaboration products');
  site = await fixture('search.html', 'https://muselux.test/search.html?type=invalid&cat=invalid');
  check(site.get('#search-count').textContent === `${expectedRecords} results`, 'Invalid URL filters fall back to all records');

  const moynatItems = catalog.filter(item => item.brand === 'moynat');
  site = await fixture('search.html', 'https://muselux.test/search.html?q=Hotel%20Moynat&type=item');
  check(moynatItems.length === 2 && site.get('#search-count').textContent.endsWith(`${moynatItems.length} results`), 'Unaccented Hotel Moynat search finds both new capsule products');

  const chromeItems = catalog.filter(item => item.brand === 'chrome-hearts');
  site = await fixture('search.html', 'file:///tmp/muselux/search.html?q=ChromeHearts&type=item');
  check(chromeItems.length > 0 && site.get('#search-count').textContent.endsWith(`${chromeItems.length} results`), 'Compact ChromeHearts alias finds every silver selection offline');
  check(site.get('#search-results').innerHTML.includes('Resale asking price'), 'Chrome Hearts search labels secondary-market asking prices');
  check(!site.get('#search-results').innerHTML.includes('U.S. reference'), 'Chrome Hearts resale results never claim a U.S. retail reference');
  for (const category of ['necklace', 'jewelry']) {
    const expected = chromeItems.filter(item => item.category === category).length;
    site = await fixture('search.html', `https://muselux.test/search.html?q=克罗心&type=item&cat=${category}`);
    check(expected > 0 && site.get('#search-count').textContent.endsWith(`${expected} results`), 'Chrome Hearts category filter: ' + category);
  }

  const perfumery = JSON.parse(fs.readFileSync(path.join(root, 'tools/perfumery.json'), 'utf8'));
  site = await fixture('perfumery.html', 'file:///tmp/muselux/perfumery.html');
  check(site.document.querySelectorAll('.perfumery-house').length === perfumery.houses.length, 'Perfumery retains every house offline');
  check(site.get('.nav-perfumery').classList.contains('active'), 'Perfumery column has an active navigation entry');
  for (const entry of perfumery.houses) {
    const product = catalog.find(item => item.id === entry.product);
    const brand = content.brands.find(brand => brand.id === product.brand);
    site = await fixture('search.html', 'file:///tmp/muselux/search.html?cat=fragrance&type=item&q=' + encodeURIComponent(brand.nameZh));
    const houseProducts = catalog.filter(item => item.category === 'fragrance' && item.brand === brand.id);
    check(site.get('#search-count').textContent.endsWith(`${houseProducts.length} results`), 'Fragrance house search returns every fragrance in its house offline: ' + brand.name);
    check(site.get('#search-results').innerHTML.includes(product.id + '.html'), 'Search links to the selected bottle: ' + brand.name);
  }

  site = await fixture('womens-style.html', 'file:///tmp/muselux/womens-style.html');
  check(site.document.querySelectorAll('.style-atlas-card').length === 3, 'All three observed looks remain readable offline');
  check(site.get('.nav-womens-style').classList.contains('active'), 'Women style column has active navigation');
  check(site.document.querySelectorAll('.style-photo-study').length === 18, 'Eighteen unique photographic studies remain readable offline');
  check(site.document.querySelectorAll('.style-creator-card').length === 4, 'Creator and photographer works have original-site references');
  const photoLinks = site.document.querySelectorAll('.style-photo-image');
  check(photoLinks.length === 18 && photoLinks.every(link => link.querySelector('img')?.getAttribute('srcset').includes('1280w')), 'Photography has responsive high-resolution image sources');
  for (const style of styleConfig.styles) {
    site = await fixture('search.html', 'file:///tmp/muselux/search.html?type=style&q=' + encodeURIComponent(style.nameZh));
    check(site.get('#search-count').textContent.endsWith('1 results'), 'Offline search finds the style: ' + style.id);
    check(site.get('#search-results').innerHTML.includes('style/' + style.id + '.html'), 'Search opens the correct style guide: ' + style.id);
    check(site.get('#search-results').innerHTML.includes('Style Inspiration'), 'Style search result is labelled editorial: ' + style.id);
    site = await fixture('style/' + style.id + '.html', 'file:///tmp/muselux/style/' + style.id + '.html');
    check(site.document.querySelectorAll('.style-brand-match').length === 3, 'Style has three sourced brand matches: ' + style.id);
    check(site.document.querySelectorAll('.style-suggestion').length === 3, 'Style has three catalog suggestions: ' + style.id);
    check(site.document.querySelectorAll('.style-photo-study').length === 6, 'Style has six relevant photographic studies: ' + style.id);
    check(site.get('.style-original-link').getAttribute('href').endsWith('.png'), 'Native-resolution PNG can be opened offline: ' + style.id);
    check(site.get('.style-frame-image').querySelector('img').getAttribute('width') === '2880', 'Source frame retains its native captured width: ' + style.id);
  }
  site = await fixture('search.html', 'https://muselux.test/search.html?type=style&cat=scarves&q=' + encodeURIComponent('拿破仑'));
  check(site.get('#search-count').textContent.endsWith('1 results'), 'Style type combines with a relevant category');
  site = await fixture('search.html', 'https://muselux.test/search.html?type=style&cat=fragrance');
  check(site.get('#search-count').textContent.endsWith('0 results'), 'Style filtering does not imply an unsupported category');

  site = await fixture('brands.html');
  for (const query of ['FRGMT', 'Alaïa', '罗意威', '摩奈', '克罗心']) {
    site.get('#brand-query').value = query;
    site.get('#brand-query').events.input();
    check(site.get('#brand-count').textContent === '1 brands', 'Brand lookup: ' + query);
    check(!site.get('#brand-results').innerHTML.includes('undefined'), 'Brand card has complete fields: ' + query);
  }
  site.get('#brand-query').value = 'Prada';
  site.get('#brand-query').events.input();
  check(site.get('#brand-results').innerHTML.includes('1 clear lip balms') && site.get('#brand-results').innerHTML.includes('1 colour-adaptive balms'), 'Filtering preserves clear and color-adaptive balm coverage');
  const renderer = site.window.MuseLuxRender;
  const hostile = renderer.result({kind:'item', value:{name:'Example', id:'example', annualEdit:true, brandName:'Brand', year:2026, priceUSD:42, yearbookTitle:'<img src=x onerror=alert(1)>', priceLabelEn:'<b>snapshot</b>'}});
  check(hostile.includes('&lt;img src=x onerror=alert(1)&gt;') && hostile.includes('&lt;b&gt;snapshot&lt;/b&gt;'), 'Search escapes annual labels without double-escaping price provenance');
  site.get('#brand-query').value = '';
  site.get('#brand-category').value = 'necklace';
  site.get('#brand-category').events.change();
  check(site.get('#brand-results').innerHTML.includes('brand/fendi.html'), 'Necklace brand filter includes Fendi annual selections');

  for (const year of [2022, 2023, 2024, 2025, 2026]) {
    site = await fixture('bags-by-year.html', `file:///tmp/muselux/bags-by-year.html#year-${year}`);
    const panels = site.document.querySelectorAll('[data-year-panel]');
    check(panels.filter(panel => !panel.hidden).length === 1 &&
      panels.find(panel => !panel.hidden).dataset.yearPanel === String(year), 'Year deep link: ' + year);
    const tabs = site.get('.year-tabs');
    const button = tabs.querySelectorAll('button').find(element => element.dataset.year === '2022');
    assert.ok(button, '2022 year control exists');
    tabs.events.click({ target: button });
    check(site.location.hash === '#year-2022', 'Year click updates location: ' + year);
    button.focus();
    tabs.events.keydown({ key: 'ArrowRight', preventDefault() {} });
    check(panels.find(panel => !panel.hidden).dataset.yearPanel === '2026', 'Year keyboard wraps at final button: ' + year);
  }

  const viewSources = fs.readdirSync(path.join(root, 'tools/research')).filter(file => /^product-views-.*\.json$/.test(file));
  const viewRecords = viewSources.flatMap(file => JSON.parse(fs.readFileSync(path.join(root, 'tools/research', file), 'utf8')).records);
  const galleryIds = [content.items.find(item => item.styleEdit && viewRecords.some(record => record.id === item.id))?.id,
    catalog.find(item => item.annualEdit && viewRecords.some(record => record.id === item.id))?.id,
    content.items.find(item => !item.styleEdit && viewRecords.some(record => record.id === item.id))?.id];
  for (const id of galleryIds) {
    assert.ok(id, 'Core, annual and dictionary gallery fixtures available');
    site = await fixture('item/' + id + '.html', 'file:///tmp/muselux/item/' + id + '.html');
    const gallery = site.get('[data-product-gallery]');
    const views = gallery.querySelectorAll('[data-gallery-view]');
    const controls = gallery.querySelector('[data-gallery-controls]');
    const buttons = controls.querySelectorAll('button');
    check(views.length >= 2 && !controls.hidden && !views[0].hidden && views.slice(1).every(view => view.hidden), 'Gallery initializes with one visible photograph: ' + id);
    controls.events.click({target: buttons[1].querySelector('img')});
    check(!views[1].hidden && views[0].hidden && buttons[1].getAttribute('aria-pressed') === 'true', 'Thumbnail image click switches view: ' + id);
    buttons[1].focus();
    controls.events.keydown({key: 'Home', preventDefault() {}});
    check(!views[0].hidden && site.document.activeElement === buttons[0], 'Home key selects and focuses first view: ' + id);
    controls.events.keydown({key: 'ArrowLeft', preventDefault() {}});
    check(!views.at(-1).hidden && site.document.activeElement === buttons.at(-1), 'Arrow key wraps gallery focus: ' + id);
    check(gallery.querySelector('[data-gallery-status]').textContent.startsWith('View ' + views.length + ' of ' + views.length), 'Gallery announces active view: ' + id);
  }

  for (const language of ['en', 'zh']) {
    const prefix = language === 'zh' ? 'zh/' : '';
    const alternate = language === 'zh' ? '' : 'zh/';
    site = await fixture(prefix + '404.html', 'https://muselux.test/missing/deep/page?q=example#section', 'https://muselux.test/' + prefix);
    const link = new URL(site.get('[data-language-switch]').getAttribute('href'));
    check(link.pathname === '/' + alternate + '404.html' && link.search === '?q=example' && link.hash === '#section', 'Hosted nested 404 uses its document base for locale links: ' + language);
  }

  // Paired language routes retain the current search and year position.
  for (const language of ['en', 'zh']) {
    const prefix = language === 'zh' ? 'zh/' : '';
    const opposite = language === 'zh' ? '' : 'zh/';
    const route = prefix + 'search.html';
    site = await fixture(route, 'https://muselux.test/' + route + '?q=' + encodeURIComponent('罗意威') + '&type=item&cat=bags#results');
    check(site.document.body.dataset.locale === language && site.window.MUSELUX_DATA.locale === language, 'Page and offline data share locale: ' + language);
    const link = new URL(site.get('[data-language-switch]').getAttribute('href'));
    check(link.pathname === '/' + opposite + 'search.html' && link.hash === '#results', 'Switch preserves page and anchor: ' + language);
    check(link.searchParams.get('q') === '罗意威' && link.searchParams.get('type') === 'item' && link.searchParams.get('cat') === 'bags', 'Switch preserves combined search filters: ' + language);
    const results = site.get('#search-results');
    check(results.querySelectorAll('a').length > 0, 'Chinese input finds products in both languages: ' + language);
    check(results.querySelectorAll('a').every(a => a.getAttribute('href').startsWith('item/')), 'Search stays within locale directory: ' + language);
    check(language === 'en' ? !/[\u3400-\u9fff]/.test(results.innerHTML) : /[\u3400-\u9fff]/.test(results.innerHTML), 'Search displays selected content language: ' + language);
    site.get('#search-query').value = 'nonexistentzzzz';
    site.get('#search-query').events.input();
    check(language === 'en' ? results.innerHTML.includes('No matches') : results.innerHTML.includes('没有找到'), 'Localized search empty state: ' + language);
    site = await fixture(prefix + 'bags-by-year.html', 'file:///tmp/muselux/' + prefix + 'bags-by-year.html#year-2024');
    check(site.get('[data-language-switch]').getAttribute('href').endsWith('bags-by-year.html#year-2024'), 'Year anchor survives offline language switch: ' + language);
    site = await fixture(prefix + 'brands.html');
    site.get('#brand-query').value = 'Prada';
    site.get('#brand-query').events.input();
    const brandMarkup = site.get('#brand-results').innerHTML;
    check(language === 'en' ? !/[\u3400-\u9fff]/.test(brandMarkup) : /[\u3400-\u9fff]/.test(brandMarkup), 'Filtered brand cards keep locale: ' + language);
    const menuControl = site.get('.menu-toggle');
    menuControl.events.click();
    check(menuControl.getAttribute('aria-label') === (language === 'en' ? 'Close navigation menu' : '关闭导航菜单'), 'Mobile menu announcement is localized: ' + language);
  }

  site = await fixture('jewelry.html');
  check(site.get('#collection-necklace') && site.get('#collection-jewelry'), 'Jewelry hub exposes both existing collections');
  check(site.document.querySelectorAll('.product-card').length === 6, 'Jewelry hub previews six existing photographed products');
  for (const route of ['cat/necklace.html', 'cat/jewelry.html', 'necklaces-by-year.html', 'item/'+catalog.find(x => x.styleEdit && x.category === 'jewelry').id+'.html']) {
    site = await fixture(route);
    check(site.get('#main-nav').querySelectorAll('a').some(a => a.getAttribute('href').endsWith('jewelry.html') && a.classList.contains('active')), 'Jewelry navigation remains active on ' + route);
    check(Boolean(site.get('.collection-trail')), 'Jewelry subdivisions remain accessible on ' + route);
  }
  site = await fixture('perfumery.html');
  check(site.get('.beauty-directory').querySelectorAll('a').length === 4, 'Beauty directory exposes four reading routes');
  for (const id of ['fragrance-houses','lip-care','color-changing-balms','lipstick-prices']) check(Boolean(site.get('#'+id)), 'Beauty route retains its stable anchor: '+id);
  site = await fixture('index.html');
  const menu = site.get('.menu-toggle');
  const nav = site.get('#main-nav');
  menu.events.click();
  check(nav.classList.contains('open') && menu.getAttribute('aria-expanded') === 'true', 'Mobile menu opens with correct expanded state');
  site.document.events.keydown({ key: 'Escape' });
  check(!nav.classList.contains('open') && menu.getAttribute('aria-expanded') === 'false', 'Escape closes mobile menu');
  menu.events.click();
  site.window.innerWidth = 900;
  site.window.events.resize();
  check(!nav.classList.contains('open'), 'Desktop resize closes mobile menu');
}

const report = {
  passed: false,
  checkedAt: new Intl.DateTimeFormat('en-CA', { timeZone: 'Asia/Shanghai', year: 'numeric', month: '2-digit', day: '2-digit' }).format(new Date()),
  timezone: 'Asia/Shanghai',
  method: 'Node VM executing actual generated HTML and data.js/render.js/main.js using a dependency-free minimal DOM fixture',
  scope: 'Behavior and offline URL checks only; no browser engine, layout, CSS or assistive-technology verification. No network calls.',
  browserTabsOpened: 0,
  browserTabsRemaining: 0,
  assertions: 0,
  checks,
  sourceHashes: Object.fromEntries(sourcePaths.map(file => [file, digest(file)])),
  contentHash: digest('tools/content.json')
};

(async () => {
  try {
    await run();
    report.passed = true;
  } catch (error) {
    report.error = error.stack || String(error);
    process.exitCode = 1;
  } finally {
    report.assertions = checks.length;
    report.fixtureHashes = Object.fromEntries([...fixturePaths].map(file => [file, digest(file)]));
    fs.writeFileSync(path.join(root, 'reports/frontend-code-validation.json'), JSON.stringify(report, null, 2) + '\n');
    console.log(`${report.passed ? 'PASS' : 'FAIL'} ${report.assertions} frontend assertions; report: reports/frontend-code-validation.json`);
    if (report.error) console.error(report.error);
  }
})();
