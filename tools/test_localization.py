"""Delivered locale contracts: paired routes, English purity, facts and navigation."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import base64,gzip,hashlib,html,json,re,unittest
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
HAN=re.compile(r'[\u3400-\u9fff]')
class Page(HTMLParser):
    def __init__(self,source):
        super().__init__();self.elements=[];self.text=[];self.feed(source)
    def handle_starttag(self,tag,attrs):self.elements.append((tag,dict(attrs)))
    def handle_data(self,value):self.text.append(value)
    def find(self,tag,**attrs):return [a for t,a in self.elements if t==tag and all(a.get(k)==v for k,v in attrs.items())]

def payload(name):
    source=(ROOT/'assets/js'/name).read_text()
    packed=re.search(r'atob\("([A-Za-z0-9+/=]+)"\)',source)[1]
    return json.loads(gzip.decompress(base64.b64decode(packed)))

class LocaleContracts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest=json.loads((ROOT/'reports/page-manifest.json').read_text())
        cls.en=[p for p in cls.manifest if not p.startswith('zh/')]
        cls.content=json.loads((ROOT/'tools/content.json').read_text())
    def test_complete_pairs_and_default_english(self):
        self.assertGreater(len(self.en),0)
        self.assertEqual(len(self.en),len(set(self.en)))
        self.assertEqual(set(self.manifest),set(self.en+['zh/'+p for p in self.en]))
        for path in self.en:
            with self.subTest(page=path):
                en=Page((ROOT/path).read_text());zh=Page((ROOT/'zh'/path).read_text())
                self.assertEqual(en.find('html')[0]['lang'],'en')
                self.assertEqual(zh.find('html')[0]['lang'],'zh-CN')
                for page,file,other in ((en,path,'zh/'+path),(zh,'zh/'+path,path)):
                    links=[a for t,a in page.elements if t=='a' and 'data-language-switch' in a]
                    self.assertEqual(len(links),1)
                    target=(ROOT/file).parent/unquote(urlsplit(links[0]['href']).path)
                    self.assertEqual(target.resolve(),(ROOT/other).resolve())
                    alternates=page.find('link',rel='alternate')
                    self.assertEqual({a.get('hreflang') for a in alternates},{'en','zh-CN','x-default'})
    def test_english_has_no_chinese_in_delivered_markup(self):
        for path in self.en:
            with self.subTest(page=path):
                # Includes titles, text, attributes, metadata, JSON-LD and comments.
                self.assertIsNone(HAN.search((ROOT/path).read_text()))
    def test_internal_navigation_stays_in_selected_locale(self):
        for path in self.manifest:
            source=(ROOT/path).read_text();page=Page(source)
            for tag,a in page.elements:
                if tag!='a' or 'data-language-switch' in a:continue
                u=urlsplit(a.get('href',''))
                if u.scheme or u.netloc or not u.path.endswith('.html'):continue
                target=((ROOT/path).parent/unquote(u.path)).resolve().relative_to(ROOT).as_posix()
                self.assertEqual(path.startswith('zh/'),target.startswith('zh/'),(path,a['href']))
    def test_search_payloads_keep_ids_prices_and_dates(self):
        en=payload('data.js');zh=payload('data.zh.js')
        self.assertEqual(en['locale'],'en');self.assertEqual(zh['locale'],'zh')
        for kind in ('items','brands','articles','styles'):
            a={x['id']:x for x in en[kind]};b={x['id']:x for x in zh[kind]}
            self.assertEqual(set(a),set(b))
            for key in a:
                for field in ('id','brand','category','priceUSD','priceStatus','priceAsOf','checkedAt','year','image','cover','reference'):
                    self.assertEqual(a[key].get(field),b[key].get(field),(key,field))
                for field in ('name','nameZh','title','tagline','oneLiner','excerpt','country','editionLabelEn','yearbookTitle','priceLabelEn','color'):
                    self.assertIsNone(HAN.search(str(a[key].get(field,''))),(key,field))
        self.assertIn('罗意威',next(b for b in en['brands'] if b['id']=='loewe')['aliases'])
    def test_chinese_product_body_coverage(self):
        products=self.content['items']+[p for key in ('bagYears','necklaceYears','jewelryYears') for year in self.content[key] for p in year['entries']]
        expected=[p for p in products if p.get('styleEdit') or p.get('annualEdit')]
        catalog=json.loads((ROOT/'tools/locales/products.zh.json').read_text())
        self.assertEqual(set(catalog),{p['id'] for p in expected})
        for product in expected:
            translation=catalog[product['id']];source=html.unescape((ROOT/'zh/item'/f'{product["id"]}.html').read_text())
            self.assertIn(translation['intro'],source)
            self.assertIn(translation['styling'],source)
            self.assertEqual(len(translation['features']),3)
            self.assertTrue(all(HAN.search(v) for v in [translation['intro'],translation['styling']]+translation['features']))
    def test_sitemap_contains_only_indexable_locale_pairs(self):
        sitemap=ET.parse(ROOT/'sitemap.xml')
        locations={x.text for x in sitemap.findall('.//{http://www.sitemaps.org/schemas/sitemap/0.9}loc')}
        base='https://lannistersyh.github.io/muselux/'
        expected={base+('' if p=='index.html' else p) for p in self.manifest if p.rsplit('/',1)[-1] not in ('404.html','search.html')}
        self.assertEqual(locations,expected)

    def test_static_languages_work_without_javascript(self):
        for path in ('cat/bags.html','brand/hermes.html','mag/mag-01.html','bags-by-year.html'):
            for prefix in ('','zh/'):
                page=Page((ROOT/(prefix+path)).read_text())
                self.assertTrue(page.find('h1'))
                self.assertFalse(page.find('meta',**{'http-equiv':'refresh'}))
                self.assertTrue(any('data-language-switch' in a for t,a in page.elements))

if __name__=='__main__':unittest.main()
