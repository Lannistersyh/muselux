(function(){'use strict';
function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
function root(){return document.body.dataset.root||''}
function routes(){return 'routeRoot' in document.body.dataset?document.body.dataset.routeRoot:root()}
function english(){return document.body.dataset.locale==='en'}
function text(en,zh){return english()?en:zh}
function usd(n){return 'US$'+Number(n).toLocaleString('en-US')}
function brand(b){
 var counts=[];
 if(b.itemCount)counts.push(text(b.itemCount+' designs','本站收录 '+b.itemCount+' 项'));
 if(b.lipstickCount)counts.push(text(b.lipstickCount+' lipstick containers','口红包装 '+b.lipstickCount+' 款'));
 if(b.lipBalmCount)counts.push(text(b.lipBalmCount+' clear lip balms','润唇膏 '+b.lipBalmCount+' 款'));
 if(b.colorBalmCount)counts.push(text(b.colorBalmCount+' colour-adaptive balms','变色润唇 '+b.colorBalmCount+' 款'));
 var alias=!english()&&b.nameZh?'<span class="brand-zh">'+esc(b.nameZh)+'</span>':'';
 return '<a class="brand-card" href="'+routes()+'brand/'+esc(b.id)+'.html"><span class="eyebrow">'+esc(b.country)+' · EST. '+esc(b.founded)+'</span><h3>'+esc(b.name)+'</h3>'+alias+'<p>'+esc(b.tagline)+'</p><span class="brand-card-bottom">'+(b.role==='collaborator'?text('Collaboration partner · ','联名品牌 · '):'')+counts.join(' · ')+' <span>↗</span></span></a>'
}
function result(r){
 var x=r.value,k=r.kind,title=k==='article'?x.title:(x.annualEdit?x.brandName+' ':'')+x.name+(!english()&&x.nameZh&&x.nameZh!==x.name?' · '+x.nameZh:''),desc=x.excerpt||x.oneLiner||x.tagline;
 var label=x.annualEdit?(x.yearbookTitle||'The Bag Yearbook')+' · '+x.year+' · '+(x.priceUSD==null?text('Price not listed','未公开报价'):usd(x.priceUSD))+(x.priceLabelEn?' · '+x.priceLabelEn:''):x.styleEdit?'The Style Edit · '+usd(x.priceUSD)+' · '+(x.priceStatus==='resale-ask'?text('Resale asking price','转售挂牌参考'):text('U.S. reference','美国参考价')):{brand:text('The Brand Atlas','品牌图鉴'),item:text('Classic Design','经典单品'),article:text('The Journal','慢读文章'),style:text('Style Inspiration · Looks and Photography','穿搭灵感 · 风格与摄影')}[k];
 var dir={brand:'brand',item:'item',article:'mag',style:'style'}[k],photo=x.archiveImage||x.image;
 var suffix=k==='style'?text(' — original video reference',' — 原视频画面引用'):x.archiveImage?text(' — photograph of a reference variant',' — 系列参考版本的实物照片'):x.image?text(' — product photograph',' — 商品实物图'):text(' — concept illustration','的概念插画');
 var visual=k==='brand'?'<span class="result-letter" aria-hidden="true">'+esc(x.name.charAt(0))+'</span>':'<img class="'+(photo?'result-photo':'')+'" src="'+root()+esc(k==='article'?x.cover:(photo||'assets/img/'+x.id+'.svg'))+'" width="90" height="70" alt="'+esc(title+suffix)+'" loading="lazy">';
 return '<a class="result-row" href="'+routes()+dir+'/'+esc(x.id)+'.html">'+visual+'<div><span class="eyebrow">'+esc(label)+'</span><h2>'+esc(title)+'</h2><p>'+esc(desc)+'</p></div><span aria-hidden="true">↗</span></a>'
}
function empty(message){return '<div class="empty-state"><p class="eyebrow">A LITTLE MORE CURIOSITY</p><h2>'+esc(message||text('Nothing found yet','暂时没有找到'))+'</h2><p>'+text('Try “Birkin” or “platinum”, or choose another category.','试试「Birkin」或「铂金」，也可以换一个品类再看看。')+'</p></div>'}
window.MuseLuxRender={escape:esc,brand:brand,result:result,empty:empty};
})();
