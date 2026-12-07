"""Build paired offline English/Chinese pages without changing research records."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode
import base64, copy, gzip, hashlib, html, json, os, posixpath, re

ROOT=Path(__file__).resolve().parents[1]
HAN=re.compile(r'[\u3400-\u9fff]')
VOID={'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}
MISSING={}
UNITS={}

def normalized(value):
    return ' '.join(html.unescape(str(value)).split())

def load_catalog(name,root=ROOT):
    path=root/'tools/locales'/name
    return json.loads(path.read_text()) if path.exists() else {}

EN=load_catalog('en.json')
EN.update(load_catalog('interface.en.json'))
ZH={english:chinese for chinese,english in EN.items() if len(english)>80 and len(chinese)>30}
ZH.update(load_catalog('zh.json'))
ZH.update({english:chinese for chinese,english in load_catalog('interface.en.json').items()})
NAMES={}

def names(data):
    result={}
    for entry in data['brands']+data['items']+[x for key in ('bagYears','necklaceYears','jewelryYears') for y in data.get(key,[]) for x in y['entries']]:
        if entry.get('nameZh'):
            result[entry['nameZh']]=entry['name']
            result[entry['name']+' '+entry['nameZh']]=entry['name']
    for category in data['categories']:result[category['nameZh']]=category['nameEn'].title()
    result.update({'法国':'France','意大利':'Italy','英国':'United Kingdom','美国':'United States','瑞士':'Switzerland','日本':'Japan','西班牙':'Spain','奥地利':'Austria','德国':'Germany','瑞典':'Sweden'})
    return result

def configure(data):
    NAMES.clear();NAMES.update(names(data))
    translations=load_catalog('products.zh.json')
    catalog=data['items']+[x for key in ('bagYears','necklaceYears','jewelryYears') for y in data.get(key,[]) for x in y['entries']]
    for item in catalog:
        entry=translations.get(item['id'])
        if not entry:continue
        ZH[normalized(item['name'])]=item['nameZh']
        ZH[normalized(item['introEn'])]=entry['intro']
        ZH[normalized(item['stylingEn'])]=entry['styling']
        ZH[normalized(item['oneLiner'])]=entry['intro'].split('。',1)[0]+'。'
        for source,target in zip(item['featuresEn'],entry.get('features',[])):ZH[normalized(source)]=target

def translate_zh(key):
    if key in ZH:return ZH[key]
    if key.endswith('｜MuseLux'):return translate_zh(key[:-8])+'｜MuseLux'
    if key.endswith(' ↗'):return translate_zh(key[:-2])+' ↗'
    for prefix,target in [('WHY IT BELONGS IN ','入选年份与依据 · '),('Price date: ','价格资料日期：'),('Source reviewed ','来源复核于 '),('Record reviewed ','记录复核于 '),('View at ','前往查看：'),('Creative partner: ','合作方：')]:
        if key.startswith(prefix):return target+translate_zh(key[len(prefix):])
    for delimiter in (' · ',' / '):
        if delimiter in key:return delimiter.join(translate_zh(part) for part in key.split(delimiter))
    for pattern,replacement in [(r'^(\d{4}) / (.+)$',lambda m:m[1]+' / '+translate_zh(m[2])),(r'^(\d+) VIEWS$',lambda m:m[1]+' 个视角'),(r'^Reported (\d{4}) retail$',lambda m:m[1]+' 年有出处的零售报价')]:
        match=re.match(pattern,key)
        if match:return replacement(match)
    return key

def translate(value,locale='en',context='text'):
    if not isinstance(value,str) or not value:return value
    key=normalized(value)
    if not key:return value
    unit=UNITS.setdefault(key,{'source':key,'contexts':set()});unit['contexts'].add(context)
    if locale=='zh':
        translated=translate_zh(key)
    elif key in EN:translated=EN[key]
    elif key in NAMES:translated=NAMES[key]
    elif key+' ↗' in EN:translated=EN[key+' ↗'].removesuffix(' ↗')
    elif key.endswith('｜MuseLux'):
        translated=translate(key[:-8],locale,context)+' | MuseLux'
    elif '｜' in key:
        translated=' | '.join(translate(part,locale,context) for part in key.split('｜'))
    elif key.endswith('。阅读品牌历史、设计细节与本站收录款式。'):
        translated=translate(key[:-len('。阅读品牌历史、设计细节与本站收录款式。')],locale,context).rstrip(' .')+'. Explore the house’s history, design details and featured pieces.'
    elif key.endswith('了解来处、辨识细节、常见尺寸与材质。'):
        translated=translate(key[:-len('了解来处、辨识细节、常见尺寸与材质。')],locale,context).rstrip(' .')+'. Discover its origins, distinctive details, common sizes and materials.'
    elif key.endswith('。以上为常见形式与历史材质线索，不构成当前供应承诺。尺寸、材质、内衬、刻印与五金配置均以具体型号为准。'):
        suffix='。以上为常见形式与历史材质线索，不构成当前供应承诺。尺寸、材质、内衬、刻印与五金配置均以具体型号为准。'
        translated=translate(key[:-len(suffix)],locale,context)+'. These are common formats and historical material references, not a statement of current availability. Sizes, materials, lining, stamps and hardware depend on the exact reference.'
    elif re.fullmatch(r'\d{4} 年资料来源',key):translated='Source for '+key[:4]
    elif re.fullmatch(r'\d{4} · .+',key) and key[7:] in NAMES:translated=key[:7]+NAMES[key[7:]]
    elif re.fullmatch(r'\d{2} / .+ / EST\. \d{4}',key):translated=' / '.join(translate(part,locale,context) for part in key.split(' / '))
    elif re.fullmatch(r'\d+ (?:个经典词条|款实物精选|篇慢读文章)',key):
        count,label=key.split(' ',1);translated=count+' '+{'个经典词条':'classic entries','款实物精选':'photographed selections','篇慢读文章':'journal articles'}[label]
    elif re.fullmatch(r'约 \d+ 分钟',key):translated='About '+re.search(r'\d+',key)[0]+' min read'
    elif re.fullmatch(r'放大查看 .+ (?:容器实物图|润唇膏实物图|实物图)',key):
        match=re.fullmatch(r'放大查看 (.+) (?:容器实物图|润唇膏实物图|实物图)',key)
        translated='Enlarge photograph: '+translate(match[1],locale,context)
    elif re.fullmatch(r'本站收录 \d+ 项',key):translated=re.search(r'\d+',key)[0]+' designs in this atlas'
    elif re.fullmatch(r'(?:口红包装|润唇膏|变色润唇) \d+ 款',key):
        label=key.split(' ',1)[0];translated=re.search(r'\d+',key)[0]+' '+{'口红包装':'lipstick containers','润唇膏':'clear lip balms','变色润唇':'colour-adaptive balms'}[label]
    elif re.fullmatch(r'本站收录 \d+ 款容器设计；同壳色号合并展示。正装价格为所列版本的美国官网美元参考，未含税。',key):
        translated=re.search(r'\d+',key)[0]+' container designs in this atlas. Shades sharing a case are grouped together. Full-size prices are official U.S. dollar references for the listed versions, before tax.'
    elif re.fullmatch(r'(?:原图|原作图片) \d+×\d+',key):translated='Original image '+key.split(' ',1)[1]
    elif re.fullmatch(r'原文 \d{4}-\d{2}-\d{2}',key):translated='Original article '+key[3:]
    elif re.fullmatch(r'\d+ 项收录：.+',key):
        count,rest=key.split(' 项收录：',1)
        rest=rest.replace('。年度卡片保留入选年份和美元价格口径。','')
        rest=rest.rstrip('。').replace(' 款 The Style Edit 实物款式',' photographed Style Edit pieces').replace(' 条年度精选',' annual selections').replace(' 个经典设计词条',' classic design entries').replace('、',', ')
        translated=count+' entries: '+rest+'.'
        if '年度卡片保留' in key:translated+=' Annual cards retain their selection year and U.S. dollar price basis.'
    elif key.endswith('；该系列的具体实物参考版本，型号和图源见详情'):
        translated=translate(key[:-len('；该系列的具体实物参考版本，型号和图源见详情')],locale,context)+'; photograph of a reference variant; see the detail page for its model and image source'
    elif key.endswith('，本站搭配推荐而非已确认视频同款'):
        translated=translate(key[:-len('，本站搭配推荐而非已确认视频同款')],locale,context)+'; a MuseLux styling suggestion, not an identified piece from the video'
    elif key.endswith('。一个细节，就是继续了解它的入口。'):
        translated=translate(key[:-len('。一个细节，就是继续了解它的入口。')],locale,context).rstrip(' .')+'. One detail can open a path to further discovery.'
    elif re.fullmatch(r'.+ (?:设计工坊|眼镜设计团队|珠宝创作工坊)',key):
        head,tail=key.rsplit(' ',1);translated=translate(head,locale,context)+' '+{'设计工坊':'Design Studio','眼镜设计团队':'Eyewear Design Team','珠宝创作工坊':'Jewellery Creation Studio'}[tail]
    elif any(delimiter in key for delimiter in [' · ',' — ',' / ','；','，','、']):
        delimiter=next(d for d in [' · ',' — ',' / ','；','，','、'] if d in key)
        parts=[translate(part,locale,context) for part in key.split(delimiter)]
        translated={'；':'; ','，':', ','、':', '}.get(delimiter,delimiter).join(parts)
        if len(parts)==2 and parts[0]==parts[1]:translated=parts[0]
    elif key.endswith(' ↗'):translated=translate(key[:-2],locale,context)+' ↗'
    elif not HAN.search(key):translated=key
    else:
        MISSING.setdefault(key,set()).add(context);translated=key
    leading=value[:len(value)-len(value.lstrip())]
    trailing=value[len(value.rstrip()):]
    if locale=='en':
        for old,new in [('，',', '),('；','; '),('：',': '),('。','.'),('、',', '),('／','/'),('（','('),('）',')'),('｜',' | ')]:translated=translated.replace(old,new)
    return leading+translated+trailing

def shorten(value,limit):
    if len(value)<=limit:return value
    candidate=value[:limit-1]
    if not HAN.search(value):candidate=candidate.rsplit(' ',1)[0]
    return candidate.rstrip(' ,;:—-')+'…'

def script_payload(data):
    raw=json.dumps(data,ensure_ascii=False,separators=(',',':')).encode()
    packed=base64.b64encode(gzip.compress(raw,compresslevel=9,mtime=0)).decode()
    return '/* Generated offline search data. Edit the canonical content and locale catalogs. */\nwindow.MUSELUX_READY=(async function(){var b=atob("'+packed+'"),a=Uint8Array.from(b,function(c){return c.charCodeAt(0)}),s=new Blob([a]).stream().pipeThrough(new DecompressionStream("gzip"));window.MUSELUX_DATA=JSON.parse(await new Response(s).text());return window.MUSELUX_DATA})();\n'

def runtime(data,locale):
    result=copy.deepcopy(data)
    for kind in ('brands','items','articles','styles'):
        for row in result.get(kind,[]):
            aliases=list(row.get('aliases',[]))
            for key in ('nameZh','title'):
                if row.get(key) and HAN.search(row[key]):aliases.append(row[key])
            if aliases:row['aliases']=list(dict.fromkeys(aliases))
    visible={'country','tagline','oneLiner','title','excerpt','name','nameZh','editionLabelEn','yearbookTitle','priceLabelEn','color'}
    def walk(value,key=''):
        if isinstance(value,dict):return {k:walk(v,k) for k,v in value.items()}
        if isinstance(value,list):return [walk(v,key) for v in value]
        if isinstance(value,str) and key in visible:return translate(value,locale,'runtime:'+key)
        return value
    result=walk(result)
    result['locale']=locale
    return result

def structured(value,locale,canonical):
    if isinstance(value,list):return [structured(v,locale,canonical) for v in value]
    if not isinstance(value,dict):return value
    out={}
    for key,item in value.items():
        if isinstance(item,(dict,list)):out[key]=structured(item,locale,canonical)
        elif isinstance(item,str) and key in {'name','description','headline'}:out[key]=translate(item,locale,'jsonld:'+key)
        else:out[key]=item
    if 'inLanguage' in out:out['inLanguage']='en' if locale=='en' else 'zh-CN'
    if out.get('@type') in {'Product','Organization','Article','CollectionPage','WebPage'} and 'url' in out:out['url']=canonical
    return out

class LocalizedHTML(HTMLParser):
    def __init__(self,source_path,locale,site_url):
        super().__init__(convert_charrefs=True)
        self.source_path=source_path;self.locale=locale;self.site_url=site_url
        self.output_path=source_path if locale=='en' else 'zh/'+source_path
        self.canonical=site_url+('' if self.output_path=='index.html' else self.output_path)
        self.out=[];self.stack=[];self.script_type=None;self.script_data=[];self.pagekind='';self.in_header=False

    def url(self,value,asset=False):
        if not value:return value
        u=urlsplit(value)
        if u.scheme or u.netloc:return value
        if not u.path:return value
        target=posixpath.normpath(posixpath.join(posixpath.dirname(self.source_path),u.path))
        if target.startswith('../') or target.startswith('/'):return value
        if target=='assets/js/data.js' and self.locale=='zh':target='assets/js/data.zh.js'
        elif target.endswith('.html') and self.locale=='zh':target='zh/'+target
        relative=posixpath.relpath(target,posixpath.dirname(self.output_path) or '.')
        query=u.query
        if target.startswith('assets/') and (ROOT/target).is_file() and target.endswith(('.css','.js')):
            query='v='+hashlib.sha256((ROOT/target).read_bytes()).hexdigest()[:12]
        if target.endswith('search.html') and query:
            pairs=[]
            for key,item in parse_qsl(query,keep_blank_values=True):
                if key=='q' and self.locale=='en':item=translate(item,'en','search-query')
                pairs.append((key,item))
            query=urlencode(pairs)
        return urlunsplit(('','',relative,query,u.fragment))

    def switch(self):
        target=self.source_path if self.locale=='zh' else 'zh/'+self.source_path
        href=posixpath.relpath(target,posixpath.dirname(self.output_path) or '.')
        current='EN' if self.locale=='en' else 'ZH'
        alternate='ZH' if self.locale=='en' else 'EN'
        lang='zh-CN' if self.locale=='en' else 'en'
        label='Switch to Chinese' if self.locale=='en' else '切换到英文'
        return '<div class="language-switch" aria-label="'+('Language' if self.locale=='en' else '语言')+'"><span aria-current="true">'+current+'</span><a data-language-switch href="'+html.escape(href,quote=True)+'" hreflang="'+lang+'" lang="'+lang+'" aria-label="'+label+'">'+alternate+'</a></div>'

    def handle_decl(self,decl):self.out.append('<!'+decl+'>')
    def handle_comment(self,value):self.out.append('<!--'+value+'-->')
    def handle_entityref(self,name):self.handle_data(html.unescape('&'+name+';'))
    def handle_charref(self,name):self.handle_data(html.unescape('&#'+name+';'))

    def handle_starttag(self,tag,attrs):
        d=dict(attrs)
        if tag=='body':self.pagekind=d.get('data-page','')
        if tag=='header':self.in_header=True
        if tag=='script':self.script_type=d.get('type','');self.script_data=[]
        if tag not in VOID:self.stack.append((tag,d))
        rewritten=[]
        for key,value in attrs:
            if value is None:rewritten.append((key,None));continue
            if key=='lang':value='en' if self.locale=='en' else 'zh-CN'
            elif key in {'alt','title','placeholder','aria-label'}:value=translate(value,self.locale,'@'+key)
            elif tag=='meta' and key=='content' and (d.get('name')=='description' or d.get('property') in {'og:title','og:description'}):
                value=translate(value,self.locale,'meta:'+str(d.get('name',d.get('property'))))
                if d.get('name')=='description' or d.get('property')=='og:description':value=shorten(value,160 if self.locale=='en' else 110)
            elif tag=='meta' and key=='content' and d.get('property')=='og:url':value=self.canonical
            elif tag=='link' and key=='href' and d.get('rel')=='canonical':value=self.canonical
            elif key in {'href','src','poster'}:value=self.url(value,key!='href')
            elif tag=='body' and key=='data-root':value=posixpath.relpath('.',posixpath.dirname(self.output_path) or '.')+'/' if posixpath.dirname(self.output_path) else ''
            rewritten.append((key,value))
        if tag=='body':
            route_root='../' if '/' in self.source_path else ''
            rewritten.extend([('data-locale',self.locale),('data-route-root',route_root)])
        if tag=='text' and self.locale=='en' and d.get('y')=='70':
            rewritten=[(k,'5.6' if k=='font-size' else '1.2' if k=='letter-spacing' else v) for k,v in rewritten]
        self.out.append('<'+tag+''.join(' '+k+('="'+html.escape(v,quote=True)+'"' if v is not None else '') for k,v in rewritten)+'>')
        if tag=='div' and 'header-actions' in d.get('class','').split():self.out.append(self.switch())

    def handle_startendtag(self,tag,attrs):
        self.handle_starttag(tag,attrs)
        if tag not in VOID:self.handle_endtag(tag)

    def handle_endtag(self,tag):
        if tag=='script':
            raw=''.join(self.script_data)
            if self.script_type=='application/ld+json':raw=json.dumps(structured(json.loads(raw),self.locale,self.canonical),ensure_ascii=False).replace('<','\\u003c')
            elif self.source_path=='404.html' and self.locale=='zh':
                raw=raw.replace(json.dumps(self.site_url),json.dumps(self.site_url+'zh/')).replace("'assets/","'../assets/").replace("['data.js','render.js','main.js']","['data.zh.js','render.js','main.js']")
            self.out.append(raw);self.script_type=None;self.script_data=[]
        if tag=='head':
            en=self.site_url+('' if self.source_path=='index.html' else self.source_path)
            zh=self.site_url+'zh/'+self.source_path
            self.out.append('<link rel="alternate" hreflang="en" href="'+en+'"><link rel="alternate" hreflang="zh-CN" href="'+zh+'"><link rel="alternate" hreflang="x-default" href="'+en+'"><meta property="og:locale" content="'+('en_US' if self.locale=='en' else 'zh_CN')+'">')
        self.out.append('</'+tag+'>')
        if tag=='header':self.in_header=False
        if any(t==tag for t,_ in self.stack):
            while self.stack.pop()[0]!=tag:pass

    def handle_data(self,value):
        if self.script_type is not None:self.script_data.append(value);return
        if self.stack and self.stack[-1][0]=='style':self.out.append(value);return
        context=self.stack[-1][0] if self.stack else 'text'
        translated=translate(value,self.locale,context)
        if self.locale=='en' and self.in_header and self.stack:
            tag,attrs=self.stack[-1]
            if tag=='a':
                classes=attrs.get('class','').split()
                if 'nav-womens-style' in classes:translated='Style'
                elif 'nav-perfumery' in classes:translated='Beauty'
                elif 'nav-brand' in classes:translated='Brands'
                elif attrs.get('href','').endswith('jewelry.html'):translated='Jewellery'
        self.out.append(html.escape(translated,quote=False))

def write_pages(root,path,source,pages,site_url):
    for locale in ('en','zh'):
        parser=LocalizedHTML(path,locale,site_url);parser.feed(source);parser.close()
        target=root/parser.output_path;target.parent.mkdir(parents=True,exist_ok=True)
        target.write_text(''.join(parser.out));pages.append(parser.output_path)

def finish():
    inventory=os.environ.get('MUSELUX_LOCALE_INVENTORY')
    if inventory:
        Path(inventory).write_text(json.dumps([{'source':k,'contexts':sorted(v['contexts'])} for k,v in UNITS.items()],ensure_ascii=False,indent=2)+'\n')
    missing_path=Path('/tmp/muselux-i18n-missing.json')
    if MISSING:
        missing_path.write_text(json.dumps([{'source':k,'contexts':sorted(v)} for k,v in MISSING.items()],ensure_ascii=False,indent=2)+'\n')
        if not inventory:raise ValueError(str(len(MISSING))+' untranslated English strings; see '+str(missing_path))
    elif missing_path.exists():missing_path.unlink()
