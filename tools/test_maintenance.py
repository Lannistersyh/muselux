"""Regression checks for recurring content updates; all mutations use temp folders."""
from pathlib import Path
from contextlib import redirect_stdout, ExitStack
from unittest.mock import patch
import copy, io, json, shutil, tempfile, unittest, html
import apply_style_edit as style
import apply_bag_yearbook as bags
import apply_jewel_yearbooks as jewels
import bag_yearbook, brand_catalog, generate, perfumery, womens_styles

ROOT=Path(__file__).resolve().parents[1]


class MaintenanceTests(unittest.TestCase):
    def fixture(self):
        temporary=tempfile.TemporaryDirectory(prefix='muselux-regression-')
        self.addCleanup(temporary.cleanup)
        root=Path(temporary.name)
        (root/'tools/research').mkdir(parents=True)
        (root/'reports').mkdir()
        shutil.copyfile(ROOT/'tools/content.json',root/'tools/content.json')
        for name in style.SOURCES+list(bags.SOURCES)+list(jewels.SOURCES):
            shutil.copyfile(ROOT/'tools/research'/name,root/'tools/research'/name)
        data=json.loads((root/'tools/content.json').read_text())
        for product in brand_catalog.products(data):
            if product.get('image'):
                target=root/product['image'];target.parent.mkdir(parents=True,exist_ok=True);target.touch()
        return root

    def run_merge(self,module,root):
        with ExitStack() as stack:
            stack.enter_context(patch.object(module,'ROOT',root))
            if hasattr(module,'DATA'):stack.enter_context(patch.object(module,'DATA',root/'tools/content.json'))
            with redirect_stdout(io.StringIO()):module.main()

    def research(self,root,name,mutate):
        path=root/'tools/research'/name
        data=json.loads(path.read_text());mutate(data)
        path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')

    def test_collection_navigation_groups_jewelry_and_preserves_routes(self):
        import navigation
        data=json.loads((ROOT/'tools/content.json').read_text())
        for active in ('necklace','jewelry'):
            nav=navigation.primary(data['categories'],active,'../')
            self.assertEqual(nav.count('href="../jewelry.html"'),1)
            self.assertNotIn('href="../cat/necklace.html"',nav)
            self.assertEqual(nav.count('class="active"'),1)
            trail=navigation.jewelry_trail(active,'../')
            self.assertIn('../cat/necklace.html',trail)
            self.assertIn('../cat/jewelry.html',trail)
        self.assertEqual(navigation.jewelry_trail('bags','../'),'')
        self.assertIn('href="../cat/bags.html"',navigation.primary(data['categories'],'bags','../'))

    def test_source_review_dates_survive_all_mergers(self):
        root=self.fixture();expected={}
        for name in style.SOURCES+list(bags.SOURCES)+list(jewels.SOURCES):
            data=json.loads((root/'tools/research'/name).read_text())
            products=data.get('products',[])+[x for key in ('years','necklaceYears','jewelryYears') for y in data.get(key,[]) for x in y['entries']]
            expected.update({x['id']:x['checkedAt'] for x in products})
        for module in (style,bags,jewels):self.run_merge(module,root)
        actual=json.loads((root/'tools/content.json').read_text())
        self.assertEqual({x['id']:x['checkedAt'] for x in brand_catalog.products(actual) if x.get('image')},expected)
        once=(root/'tools/content.json').read_bytes()
        for module in (style,bags,jewels):self.run_merge(module,root)
        self.assertEqual((root/'tools/content.json').read_bytes(),once)

    def test_fresh_core_date_and_fractional_usd(self):
        root=self.fixture()
        def change(data):data['products'][0].update(checkedAt='2026-10-23',priceUSD=1234.56)
        self.research(root,style.SOURCES[0],change)
        self.run_merge(style,root)
        product=next(x for x in json.loads((root/'tools/content.json').read_text())['items'] if x.get('priceUSD')==1234.56)
        self.assertIn('23 October 2026',product['priceContextEn'])
        self.assertEqual(generate.usd(product['priceUSD']),'US$1,234.56')
        self.assertIn('US$1,234.56',product['priceRange'])
        self.assertIn('23 October 2026',generate.price_note([product]))

    def test_replace_core_product_removes_old_brand_reference(self):
        root=self.fixture()
        path=root/'tools/research'/style.SOURCES[0]
        data=json.loads(path.read_text());old=data['products'][0]['id']
        data['products'][0]['id']='replacement-product';path.write_text(json.dumps(data))
        self.run_merge(style,root)
        merged=json.loads((root/'tools/content.json').read_text())
        self.assertNotIn(old,{x['id'] for x in merged['items']})
        self.assertFalse(any(old in b['classicItems'] for b in merged['brands']))
        self.assertTrue(any('replacement-product' in b['classicItems'] for b in merged['brands']))

    def test_classic_id_collision_is_rejected(self):
        root=self.fixture()
        self.research(root,style.SOURCES[0],lambda d:d['products'][0].update(id='birkin'))
        with self.assertRaisesRegex(AssertionError,'collision'):self.run_merge(style,root)

    def test_fifth_editorial_slot_preserves_existing_products(self):
        root=self.fixture()
        def fifth(data):
            watches=[x for x in data['products'] if x['category']=='watches'][:4]
            data['products']=[x for x in data['products'] if x['category']!='watches']+watches
            product=copy.deepcopy(next(x for x in data['products'] if x['category']=='watches'))
            product['id']='fifth-watch';data['products'].append(product)
        self.research(root,'watches-fragrance.json',fifth)
        self.run_merge(style,root)
        data=json.loads((root/'tools/content.json').read_text())
        self.assertEqual(sum(x.get('styleEdit',False) and x['category']=='watches' for x in data['items']),5)
        def sixth(data):
            product=copy.deepcopy(data['products'][-1]);product['id']='sixth-watch';data['products'].append(product)
        self.research(root,'watches-fragrance.json',sixth)
        with self.assertRaisesRegex(AssertionError,'three to five'):self.run_merge(style,root)

    def test_expanded_silver_edit_preserves_existing_products(self):
        root=self.fixture()
        original=json.loads((root/'tools/content.json').read_text())
        original_ids={x['id'] for x in original['items']}
        count=sum(x.get('styleEdit',False) and x['category']=='jewelry' for x in original['items'])
        def expand(data):
            example=next(x for x in data['products'] if x['category']=='jewelry')
            for n in range(8-count):
                clone=copy.deepcopy(example);clone['id']='additional-silver-'+str(n);data['products'].append(clone)
        self.research(root,'chrome-hearts-products.json',expand)
        self.run_merge(style,root)
        merged=json.loads((root/'tools/content.json').read_text())
        self.assertTrue(original_ids<={x['id'] for x in merged['items']})
        self.assertEqual(sum(x.get('styleEdit',False) and x['category']=='jewelry' for x in merged['items']),8)
        def overflow(data):
            clone=copy.deepcopy(next(x for x in data['products'] if x['category']=='jewelry'))
            clone['id']='ninth-silver';data['products'].append(clone)
        self.research(root,'chrome-hearts-products.json',overflow)
        with self.assertRaisesRegex(AssertionError,'up to eight'):self.run_merge(style,root)

    def test_twelve_bag_edit_keeps_existing_records_and_rejects_thirteenth(self):
        root=self.fixture()
        original=json.loads((root/'tools/content.json').read_text())
        self.run_merge(style,root)
        merged=json.loads((root/'tools/content.json').read_text())
        self.assertEqual(sum(x.get('styleEdit',False) and x['category']=='bags' for x in merged['items']),12)
        by_id={x['id']:x for x in merged['items']}
        for product in original['items']:
            self.assertEqual(by_id[product['id']],product)
        for key in ('bagYears','necklaceYears','jewelryYears'):
            self.assertEqual(merged[key],original[key])
        margaux=next(x for x in merged['items'] if x.get('styleEdit') and x['brand']=='the-row')
        captured={}
        with patch.object(generate,'page',lambda path,title,desc,content,*args,**kw:captured.update({path:content})):
            generate.productpage(margaux)
        self.assertIn(html.escape(margaux['availabilityEn']),captured['item/'+margaux['id']+'.html'])
        def overflow(data):
            clone=copy.deepcopy(data['products'][0]);clone['id']='thirteenth-bag';data['products'].append(clone)
        self.research(root,'bag-edit-expansion.json',overflow)
        with self.assertRaisesRegex(AssertionError,'up to twelve'):self.run_merge(style,root)

    def test_resale_asking_price_never_becomes_brand_retail(self):
        root=self.fixture();self.run_merge(style,root)
        merged=json.loads((root/'tools/content.json').read_text())
        product=next(x for x in merged['items'] if x.get('priceStatus')=='resale-ask')
        self.assertIn('Resale listing',product['priceContextEn'])
        self.assertNotIn('Official',product['priceContextEn'])
        self.assertIn('resale asking price',product['priceRange'])
        captured={}
        with patch.object(generate,'page',lambda path,title,desc,content,*args,**kw:captured.update({path:content})):
            generate.productpage(product)
        markup=captured['item/'+product['id']+'.html']
        self.assertIn('RESALE ASKING PRICE',markup)
        self.assertNotIn('U.S. RETAIL REFERENCE',markup)
        self.assertNotIn('View at Chrome Hearts',markup)
        self.assertIn(html.escape(product['sellerName']),markup)
        self.assertIn(html.escape(product['itemCondition']),markup)
        if product.get('itemConditionDetails'):self.assertIn(html.escape(product['itemConditionDetails']),markup)
        self.assertIn('Merchant listing &amp; USD asking price',markup)
        self.assertIn('USD resale ask',generate.stylecard(product))
        missing=copy.deepcopy(product);missing.pop('sellerName')
        with self.assertRaisesRegex(AssertionError,'missing resale sellerName'):style.validate_resale(missing)

    def test_resale_promotion_note_survives_merge_and_render(self):
        root=self.fixture()
        note='CYBER10 advertised; confirm eligibility & final checkout price.'
        def qualify(data):
            product=next(x for x in data['products'] if x.get('priceStatus')=='resale-ask')
            product.update(priceUSD=2655,priceQualificationEn=note)
        self.research(root,'chrome-hearts-products.json',qualify)
        self.run_merge(style,root)
        product=next(x for x in json.loads((root/'tools/content.json').read_text())['items'] if x.get('priceQualificationEn')==note)
        self.assertEqual(product['priceUSD'],2655)
        self.assertIn(note,product['priceContextEn'])
        self.assertIn(note,womens_styles.price_context(product))
        card=generate.stylecard(product)
        captured={}
        with patch.object(generate,'page',lambda path,title,desc,content,*args,**kw:captured.update({path:content})):
            generate.productpage(product)
        for markup in (card,captured['item/'+product['id']+'.html']):
            self.assertIn('US$2,655',markup)
            self.assertIn(html.escape(note),markup)
            self.assertNotIn(note,markup)
        plain=copy.deepcopy(product);plain.pop('priceQualificationEn')
        self.assertNotIn('CYBER10',style.price_context(plain))

    def test_new_yearbook_cutoff_is_kept(self):
        root=self.fixture()
        def change(data):
            for y in data['years']:
                y['cutoff']='2026-10-23'
                for x in y['entries']:x['checkedAt']=max(x.get('checkedAt',''),'2026-10-23')
        self.research(root,'bag-years-2026.json',change)
        self.run_merge(bags,root)
        data=json.loads((root/'tools/content.json').read_text())
        self.assertEqual(data['bagYears'][-1]['cutoff'],'2026-10-23')
        captured={}
        bag_yearbook.render(data,lambda path,title,desc,content,*args,**kw:captured.update({path:content}),{b['id']:b for b in data['brands']})
        self.assertIn('The 2026 edit covers evidence available by 23 October 2026.',captured['bags-by-year.html'])

    def test_future_evidence_and_price_are_rejected(self):
        for module in (bags,jewels):
            with self.subTest(module=module.__name__):
                year={'year':2026,'yearToDate':True,'cutoff':'2026-10-24','entries':[{'id':'test','checkedAt':'2026-10-23'}]}
                with self.assertRaises(AssertionError):module.evidence_cutoff(year)
                with self.assertRaises(AssertionError):module.validate_sources([{'publishedAt':'2026-10-24'}],module.iso_date('2026-10-23','test'),'test')
        with self.assertRaises(AssertionError):style.validate_price_dates({'id':'test','checkedAt':'2026-10-23','priceAsOf':'2026-10-24'})

    def test_retrospective_evidence_remains_valid(self):
        for module in (bags,jewels):
            year={'year':2024,'entries':[{'id':'test','checkedAt':'2026-10-19'}]}
            cutoff=module.evidence_cutoff(year)
            module.validate_sources([{'publishedAt':'2025-05-20'}],cutoff,'2024 retrospective')

    def test_visible_article_date_matches_metadata(self):
        article=generate.D['articles'][0];captured={}
        with patch.dict(article,{'date':'2026-10-23'}),patch.object(generate,'page',lambda path,title,desc,content,*args,**kw:captured.update({path:content})):
            fragment=generate.card(article)
            generate.detailpages()
        marker='<time datetime="2026-10-23">2026.10.23</time>'
        self.assertIn(marker,fragment)
        self.assertIn(marker,captured['mag/'+article['id']+'.html'])

    def test_structured_data_cannot_break_out_of_script(self):
        value={'name':'A </script><script>alert(1)</script> bag'}
        encoded=generate.json_script(value)
        self.assertNotIn('<',encoded)
        self.assertEqual(json.loads(encoded),value)

    def test_perfumery_keeps_existing_products_and_category_bounds(self):
        root=self.fixture()
        original=json.loads((root/'tools/content.json').read_text())
        self.run_merge(style,root)
        merged=json.loads((root/'tools/content.json').read_text())
        self.assertEqual({x['id'] for x in original['items']},{x['id'] for x in merged['items']})
        self.assertEqual(sum(x.get('styleEdit',False) and x['category']=='fragrance' for x in merged['items']),10)
        def overflow(data):
            clone=copy.deepcopy(data['products'][0]);clone['id']='eleventh-fragrance';data['products'].append(clone)
        self.research(root,'perfumery-products.json',overflow)
        with self.assertRaisesRegex(AssertionError,'up to ten'):self.run_merge(style,root)

    def test_perfumery_selection_rejects_duplicate_houses_and_wrong_category(self):
        root=self.fixture()
        config=json.loads((ROOT/'tools/perfumery.json').read_text())
        target=root/'tools/perfumery.json'
        data=json.loads((root/'tools/content.json').read_text())
        target.write_text(json.dumps(config))
        self.assertEqual(len(perfumery.selection(data,root)),5)
        config['houses'][1]=copy.deepcopy(config['houses'][0])
        target.write_text(json.dumps(config))
        with self.assertRaisesRegex(ValueError,'distinct houses'):perfumery.selection(data,root)
        config=json.loads((ROOT/'tools/perfumery.json').read_text())
        config['houses'][0]['product']=next(x['id'] for x in data['items'] if x.get('styleEdit') and x['category']=='bags')
        target.write_text(json.dumps(config))
        with self.assertRaisesRegex(ValueError,'photographed fragrances'):perfumery.selection(data,root)

    def test_color_adaptive_balms_require_evidence_and_merge_shared_cases(self):
        root=self.fixture()
        path=root/'tools/research/color-changing-balms.json'
        original=json.loads((ROOT/'tools/research/color-changing-balms.json').read_text())
        shutil.copyfile(ROOT/'tools/research/lip-balms.json',root/'tools/research/lip-balms.json')
        data=json.loads((root/'tools/content.json').read_text())
        path.write_text(json.dumps(original))
        selected=perfumery.color_balms.selection(data,root)
        self.assertEqual(len(selected),3)
        self.assertEqual(sum(not e.get('sharedContainerWith') for e,b in selected),2)
        for field,value,message in [('kind','refill','full-size USD'),('mechanism','temperature-sensing','sourced mechanism'),('mechanismSource','http://example.com','HTTPS sources')]:
            changed=copy.deepcopy(original);changed['entries'][0][field]=value;path.write_text(json.dumps(changed))
            with self.assertRaisesRegex(ValueError,message):perfumery.color_balms.selection(data,root)
        for change in ({'sharedContainerWith':'hermes-lip-care-balm'},{'image':'duplicate.webp'}):
            changed=copy.deepcopy(original);next(e for e in changed['entries'] if e.get('sharedContainerWith')).update(change);path.write_text(json.dumps(changed))
            with self.assertRaisesRegex(ValueError,'Same-container shades'):perfumery.color_balms.selection(data,root)
        for entry,brand in selected:
            links=perfumery.color_balms.brand_links(selected,brand['id'],generate.usd)
            self.assertIn('../perfumery.html#color-balm-'+entry['id'],links)
            self.assertNotIn('../perfumery.html#color-balm-'+next(e['id'] for e,b in selected if b['id']!=brand['id']),links)

    def test_clear_lip_care_rejects_shade_and_refill_substitutions(self):
        root=self.fixture()
        path=root/'tools/research/lip-balms.json'
        original=json.loads((ROOT/'tools/research/lip-balms.json').read_text())
        data=json.loads((root/'tools/content.json').read_text())
        path.write_text(json.dumps(original))
        selected=perfumery.lip_balms.selection(data,root)
        self.assertEqual(len(selected),3)
        for field,value,message in [('kind','refill','full-size USD'),('currency','EUR','full-size USD'),('tint','pink','clear, unisex'),('audience','men-only','clear, unisex'),('brand','unknown','existing brand archive')]:
            changed=copy.deepcopy(original)
            changed['entries'][0][field]=value
            path.write_text(json.dumps(changed))
            with self.assertRaisesRegex(ValueError,message):
                perfumery.lip_balms.selection(data,root)
        changed=copy.deepcopy(original)
        changed['entries'][1].update(brand=changed['entries'][0]['brand'],packagingId=changed['entries'][0]['packagingId'])
        path.write_text(json.dumps(changed))
        with self.assertRaisesRegex(ValueError,'container variants must be merged'):
            perfumery.lip_balms.selection(data,root)
        for entry,brand in selected:
            links=perfumery.lip_balms.brand_links(selected,brand['id'],generate.usd)
            self.assertIn('../perfumery.html#lip-balm-'+entry['id'],links)
            self.assertNotIn('../perfumery.html#lip-balm-'+next(e['id'] for e,b in selected if b['id']!=brand['id']),links)

    def test_lipstick_prices_require_twenty_unique_full_size_examples(self):
        root=self.fixture()
        path=root/'tools/research/lipstick-prices.json'
        original=json.loads((ROOT/'tools/research/lipstick-prices.json').read_text())
        path.write_text(json.dumps(original))
        data=json.loads((root/'tools/content.json').read_text())
        self.assertEqual(len(perfumery.lipstick_selection(data,root)),20)
        for field,value in [('kind','refill'),('currency','EUR'),('refill',{})]:
            changed=copy.deepcopy(original)
            changed['entries'][0][field]=value
            path.write_text(json.dumps(changed))
            with self.assertRaisesRegex(ValueError,'full-size format and USD'):
                perfumery.lipstick_selection(data,root)
        changed=copy.deepcopy(original)
        changed['entries'].pop()
        path.write_text(json.dumps(changed))
        with self.assertRaisesRegex(ValueError,'twenty'):
            perfumery.lipstick_selection(data,root)
        changed=copy.deepcopy(original)
        changed['entries'][1]['reference']=changed['entries'][0]['reference']
        changed['entries'][1]['brand']=changed['entries'][0]['brand']
        path.write_text(json.dumps(changed))
        with self.assertRaisesRegex(ValueError,'unique'):
            perfumery.lipstick_selection(data,root)
        changed=copy.deepcopy(original)
        changed['entries'][1]['packagingId']=changed['entries'][0]['packagingId']
        path.write_text(json.dumps(changed))
        with self.assertRaisesRegex(ValueError,'container designs'):
            perfumery.lipstick_selection(data,root)
        changed=copy.deepcopy(original)
        next(e for e in changed['entries'] if e.get('fullSizeComponents'))['priceUSD']+=1
        path.write_text(json.dumps(changed))
        with self.assertRaisesRegex(ValueError,'include its case and colour'):
            perfumery.lipstick_selection(data,root)
        path.write_text(json.dumps(original))
        perfumery.annotate_lipstick_brands(data)
        self.assertEqual(sum(b['lipstickCount'] for b in data['brands']),20)
        self.assertTrue(all(b['lipstickCount'] for b in data['brands'] if b.get('role')=='beauty'))

    def test_only_retired_generated_pages_are_removed(self):
        temporary=tempfile.TemporaryDirectory(prefix='muselux-retirement-');self.addCleanup(temporary.cleanup)
        root=Path(temporary.name);(root/'item').mkdir()
        old=root/'item/old.html';keep=root/'item/current.html';custom=root/'custom.html'
        for path in (old,keep,custom):path.write_text('content')
        generate.retire_pages(['item/old.html','item/current.html'],['item/current.html'],root)
        self.assertFalse(old.exists());self.assertTrue(keep.exists());self.assertTrue(custom.exists())
        with self.assertRaises(ValueError):generate.retire_pages(['../outside.html'],[],root)
        self.assertTrue(custom.exists())

    def style_fixture(self):
        root=self.fixture()
        config=json.loads((ROOT/'tools/womens_styles.json').read_text())
        target=root/'tools/womens_styles.json';target.write_text(json.dumps(config))
        for style in config['styles']:
            frame=style['frame']
            paths=[frame['path'],frame.get('originalPath',frame['path'])]+[v['path'] for v in frame.get('variants',[])]
            for path in paths:
                file=root/path;file.parent.mkdir(parents=True,exist_ok=True);file.touch()
        for photo in config.get('photography',{}).get('photos',[]):
            for variant in photo['variants']:
                file=root/variant['path'];file.parent.mkdir(parents=True,exist_ok=True);file.touch()
        data=json.loads((root/'tools/content.json').read_text())
        return root,config,target,data

    def test_style_atlas_rejects_unknown_products_and_unobserved_times(self):
        root,config,target,data=self.style_fixture()
        self.assertEqual(len(womens_styles.load(data,root)['config']['styles']),3)
        config['styles'][0]['products'][0]['id']='unverified-product'
        target.write_text(json.dumps(config))
        with self.assertRaises(KeyError):womens_styles.load(data,root)
        config=json.loads((ROOT/'tools/womens_styles.json').read_text())
        config['styles'][0]['observations'][0]['time']=1000
        target.write_text(json.dumps(config))
        with self.assertRaisesRegex(ValueError,'outside source video'):womens_styles.load(data,root)

    def test_style_photography_rejects_unlicensed_or_repeated_source_images(self):
        root,config,target,data=self.style_fixture()
        config['photography']['photos'][0]['licenseStatus']='copyright-reserved-link-only'
        target.write_text(json.dumps(config))
        with self.assertRaisesRegex(ValueError,'website-use license'):womens_styles.load(data,root)
        config=json.loads((ROOT/'tools/womens_styles.json').read_text())
        config['photography']['photos'][1]['sourceSha256']=config['photography']['photos'][0]['sourceSha256']
        target.write_text(json.dumps(config))
        with self.assertRaisesRegex(ValueError,'Duplicate photography source'):womens_styles.load(data,root)

    def test_style_guides_preserve_catalog_and_dated_price_provenance(self):
        data=json.loads((ROOT/'tools/content.json').read_text());before=copy.deepcopy(data)
        atlas=womens_styles.load(data);captured={}
        womens_styles.render(atlas,lambda path,title,desc,content,*args,**kw:captured.update({path:content}))
        self.assertEqual(data,before)
        for style in atlas['config']['styles']:
            source=captured['style/'+style['id']+'.html']
            self.assertIn('非已确认视频同款',source)
            for selection in style['products']:
                product=atlas['catalog'][selection['id']]
                self.assertIn(html.escape(womens_styles.price_context(product)),source)
                self.assertIn(bag_yearbook.price_text(product),source)

    def test_style_pages_use_the_same_safe_retirement_rules(self):
        temporary=tempfile.TemporaryDirectory(prefix='muselux-style-retirement-');self.addCleanup(temporary.cleanup)
        root=Path(temporary.name);(root/'style').mkdir()
        old=root/'style/old-look.html';keep=root/'style/keep-look.html'
        old.write_text('old');keep.write_text('keep')
        generate.retire_pages(['style/old-look.html','style/keep-look.html'],['style/keep-look.html'],root)
        self.assertFalse(old.exists());self.assertTrue(keep.exists())
        with self.assertRaises(ValueError):generate.retire_pages(['style/../../outside.html'],[],root)


if __name__=='__main__':unittest.main()
