# MuseLux｜品味 · 工艺 · 传奇

一本可以离线阅读的奢侈品小杂志，支持全站英文与中文切换，默认英文。原生 HTML / CSS / JavaScript，无后端、无登录、无交易。

在线阅读：**https://lannistersyh.github.io/muselux/**  
源码仓库：**https://github.com/Lannistersyh/muselux**

手机可用 Safari、Chrome 或 Edge 直接打开在线地址，也可以分享链接给其他人。网站为公开阅读项目，无需注册账号。


## 全站双语 · 2026-12-07

原有网址默认英文，中文对应页位于 `zh/`。240组页面覆盖品类、164个单品、44份品牌图鉴、三类年鉴、文章、穿搭与美妆；顶部 EN / ZH 切换保持同页、搜索条件和年份锚点。页面正文、标题、图片说明与搜索展示在生成时本地化，静态阅读和语言链接不依赖 JavaScript；每种语言使用独立离线搜索数据。视频引用与品牌实物图片保留原始画面和署名。

英文页面全量检查中文字符及中文标点，并检查标题、替代文字、元数据与结构化数据；发现未翻译的新中文内容时构建失败，不能带缺失翻译发布。中文补齐136份实物/年度单品的主要介绍、三项细节及搭配建议。通过25项维护回归、7项双语契约测试、150项前端行为断言、480页静态链接/资源核验，以及两次构建一致性。浏览器实测320、375、1192与1440像素宽度的包袋页和搜索；修复窄屏头部与英文筛选换行问题。491份既有内容、研究证据与图片文件保持原字节，价格、复核日期、年度证据截止日未变。验收见 `reports/bilingual-2026-12-07.json`。

双语内容提交 `23bb8b786a63bde7789f4530c605f0955081d89b` 已通过 GitHub Pages 构建，全部 **502 个本轮变更公开文件** 与提交逐字节一致。

维护翻译时编辑 `tools/locales/en.json`、`interface.en.json`、`zh.json` 与 `products.zh.json`，运行 `python3 tools/check_site.py`；勿直接修改生成的 HTML 或压缩搜索数据。产品中文译文以单品ID保存，同一英文原文在不同年度采用相同译文，原始研究记录仍为事实依据。

2026-11-13 在 **香氛与美妆 → 男士日常润唇** 中补充3款无色、男女通用的润唇膏：Hermès Lip Care Balm（US$86）、Prada Balm U000（US$50，复核时缺货）及Gucci 1 Joslyn Clair（US$50）。每款含不同包装的实物图、英文介绍、光泽说明、具体参考编号与完整正装美元价格；三个品牌图鉴同步增加润唇膏入口和计数。原有20种口红包装、164条核心/年度商品与历史报价保持。22项维护回归、111项前端断言、239页静态检查及两次构建一致性通过；来源见 `tools/research/lip-balms.json`，验收见 `reports/lip-balms-validation.json`。

润唇膏内容提交 `8ceb70ae62476cbd064cfe16e1cdb383fb76f8d3` 已通过GitHub Pages构建，255个公开页面、资源与本次变更文件均与本地逐字节一致。发布验收见 `reports/lip-balms-deployment.json`。

2026-11-13 补充 **变色润唇**：Dior Addict Lip Glow 001 Pink（US$42）、Tom Ford Soleil Lip Blush 3g（US$64）及Prada Balm U001 Astral Pink（US$50）。三款均有品牌官网明确的pH自适应显色说明；Dior与Tom Ford增加两张实物图，Prada U001与已有U000银色方管合并展示外壳，避免按色号重复放图。三家品牌图鉴同步关联具体版本。正装报价保留页面快照口径，Tom Ford为4天前抓取的官网快照并有美国零售商交叉核对；原有无色润唇膏、20种口红包装、核心/年度数据与历史报价保持。23项维护回归、111项前端断言、239页静态检查和两次构建一致性通过；来源见 `tools/research/color-changing-balms.json`，验收见 `reports/color-changing-balms-validation.json`。

变色润唇内容提交 `d4f9ebcc36ab0d6ff4c4b9623bd49cf092be89b4` 已通过GitHub Pages构建，254个公开页面、资源与本次变更文件均与本地逐字节一致。发布验收见 `reports/color-changing-balms-deployment.json`。

## 栏目整理与代码审查 · 2026-11-13

主导航将项链和其他首饰归入“珠宝与配饰”，新增 `jewelry.html` 总览及分类回链；六个原品类、所有商品和年鉴网址保留。“香氛与美妆”以四个入口分别浏览香氛品牌、日常无色润唇、变色润唇、口红包装与价格，现有商品锚点和20种容器保持。

修复品牌筛选后润唇膏计数丢失、商品与文章所属栏目未高亮，以及搜索标签未完整转义的问题；静态核验新增重复HTML ID检查。通过24项Python维护回归、128项前端断言、240页链接/锚点/数据/资源检查与两次构建一致性；395张位图完整解码。488份来源、图片及配置保持原字节，未改动价格或核验日期。未运行播种或旧插画覆盖脚本；本轮无浏览器视觉测试、无外部商品价格复核。完整范围与来源摘要见 `reports/structure-code-audit-2026-11-13.json`。

栏目整理内容提交 `ba99c912a922053c3ff9e688b7b1dc5ca8c5360f` 已通过 GitHub Pages 构建，256 个变更公开文件与本地逐字节一致。发布记录见 `reports/structure-deployment-2026-11-13.json`。

## 打开方式

直接双击本目录的 **index.html**，使用当前版本的 Chrome、Edge 或 Safari 打开。无需安装软件包、启动服务器或运行构建命令。也可以将整个目录复制到另一台电脑后打开。

所有页面已预生成完整 HTML。图片、字体与搜索数据均在本地；断网不会影响正文、插画、品牌筛选和搜索。资料外链需要联网。禁用 JavaScript 时正文和站内链接仍可阅读，筛选、搜索和订阅演示需要 JavaScript。

## 内容与页面

- **44 个品牌档案：40 个商品／美妆品牌 + 4 个合作/联名品牌**，覆盖全部单品。新增 LOEWE、Miu Miu、The Row、Diesel、Balenciaga、Alaïa、Saint Laurent、Chloé、David Yurman、Swarovski、FRED、Boucheron、Pomellato、Moynat、Chrome Hearts、Diptyque、Le Labo、Byredo、Maison Francis Kurkdjian、Jo Malone London；Baccarat为晶红香氛创作合作品牌，adidas、Versace、fragment design 单独标注为联名品牌。
- 品牌页包含原创介绍、有来源的历史时间线、设计细节，以及按品类归集的全部本站款式。164 个单品详情与品牌页双向关联；9 条品牌合作/联名同时链接参与品牌。索引、品类筛选和搜索同步收录，品牌卡片数量由完整目录计算。
- **The Style Edit：46 款实物图商品，包包 12 款，项链 8 款、首饰 7 款，腕表与丝巾各 5 款，香水 9 款**。每款包含英文介绍、三条设计细节、搭配建议、具体型号或商家挂牌编号、材质尺寸、明确口径的美元参考价及商品/图片来源。首页支持按品类切换，各品类页优先显示本站实物精选，包袋扩展至12款，腕表和丝巾保留3–5个位置，项链与首饰支持3–8款，香水支持至9款；新增款保留原有内容。
- **The Bag Yearbook：2022–2026，每年 4 款热门精选 + 2 款限量/限定款，共 30 条年度记录。** 包含实物图、英文设计与搭配介绍、当年入选依据、发行信息和有来源的美元价格。首页与包袋页提供入口，独立页面 `bags-by-year.html` 支持五年份切换和年份直达链接。
- **The Necklace Yearbook / The Jewelry Yearbook：项链与首饰各 30 条年度记录，共新增 60 条。** 两个独立页面同样覆盖 2022–2026，每年各 4 款热门精选 + 2 款限量/限定联名；首饰以戒指、手链和耳饰为主。首页提供三类年鉴入口，品类页与站内搜索同步收录。
- 另保留 28 个经典设计词条，共 **74 个核心单品页**；鞋履与墨镜作为生活配件扩展收录于首饰品类。未核实具体美元型号的经典词条直接提示向美国官方渠道询价，不做汇率猜算。
- 12 篇原创杂志文章，每篇正文至少 800 个中文字；正文不依赖在线加载。
- 6 个原有品类页及网址保留；主导航将项链和其他首饰合入“珠宝与配饰”，新增 `jewelry.html` 总览。香水按单品浏览，香氛与美妆按品牌、护理和包装主题浏览。
- 三类年度栏目共有 90 个英文详情页；全站共 **164 个单品/年度详情页、240 页 HTML**。
- The Style Edit 的46张本地首图照片约 4.2 MiB，新增包袋资源保存于 `assets/img/bag-edit/`，年度包袋照片另存于 `assets/img/bag-years/`，新增项链与首饰的 60 张实物照片保存于 `assets/img/jewel-years/`；另有 42 个原创 SVG。照片逐款署名并保留原图来源，未声称获得开放图片许可；没有复制第三方文章。

2026-11-06 **Symboles 双面奖章项链**：新增 CHANEL J13863 白色天然珍珠母贝、18K 黄金及钻石款，项链实物精选现为8款。美国官网快照显示 US$36,550；两张官方实拍分别展示正面与三分之四侧面，本地完整画面为2112及2400像素方图，共412,820字节，未放大或生成式改绘。英文介绍、材质和双面工艺随具体型号整理，未猜测链长，未标注为编号限量或限量联名；UAE官网的11月1日到店信息不作全球首次发售日期。原有163条单品和全部年度报价及截止日保持。全站现为235页、40品牌、164条详情、164个图库及332次图片展示；20项维护回归、111项前端断言、静态链接和两次构建一致性通过。来源见 `tools/research/chanel-symboles-2026-11-06-evidence.json`，验收见 `reports/daily-update-2026-11-06.json`。

本轮内容提交 `ffaf0e0b2bef854021b4931850d49ed4f5b44ff0` 已通过 GitHub Pages 构建，全部 250 个公开页面、资源及本轮变更文件与本地逐字节一致；发布记录见 `reports/daily-deployment-2026-11-06.json`。

2026-10-29 **包袋实物精选扩展至12款**：保留原有五款，增加Bottega Veneta Small Andiamo、Balenciaga Rodeo Medium、Alaïa Le Teckel Medium、The Row Soft Margaux 15、Miu Miu Wander、LOEWE Large Amazona 180及Louis Vuitton Speedy Bandoulière 20（Green Asnières）。新增七个英文详情页和14个品牌实物图展示资源，共1,779,902字节；每款含具体型号、材质尺寸、三条设计细节、搭配建议及USD价格。四款价格由当日官方美国页HTML/嵌入状态核对，三款保留单独标注的官方页面快照口径；The Row核验时售罄的状态在详情明确显示。页面顶部直接显示“12款实物精选”，品牌页、首页与搜索同步收录。现为234页HTML、40品牌、163单品/年度详情、330次产品图库展示。来源见 `tools/research/bag-edit-expansion-evidence.json`，验收见 `reports/bag-edit-expansion-validation.json`。

包袋扩展内容提交 `e87567975dacceacc2c2c1d3fc66236487de7d2f` 已完成GitHub Pages构建，全部 **275个公开页面、图片及本轮变更文件** 与本地逐字节一致；发布证据见 `reports/bag-edit-expansion-deployment.json`。

2026-10-29 **经典设计封面重做**：28个经典词条在首页、六品类页、相关品牌页及搜索中，统一改用各自已有来源记录的代表型号实物照片。LOVE展示螺钉手镯，Juste un Clou展示钉形手镯，Trinity展示三色环；封面以作品本身的轮廓、材质和光影为主体，采用留白、细字标与简洁细线版式。栏目改名为“经典设计档案”。28张照片文件各不相同，原始照片及详情图库保持；列表只调整显示比例，不重绘商品。全站227页、19项维护回归、111项前端断言和两次构建一致性通过，详细验收与设计参考见 `reports/classic-covers-validation.json`。

内容提交 `087e06ad5617692b4ab324c6b1e15ac447d8dffd` 已完成GitHub Pages构建，全部 **274个公开页面、封面照片及本轮变更文件** 与本地逐字节一致，首轮请求全部通过；记录见 `reports/classic-covers-deployment-validation.json`。

2026-10-28 **穿搭灵感摄影参考扩展**：保留原有6张，新增12张Pexels实拍，Mob Wife、Napoleon Core、Polished Heiress现各 **6张，共18张**。分别增加墙影与动物纹外套、影院与楼梯造型、黑裙羽饰、黑金双排扣、领口珠饰、粉色蝴蝶结、纹理短裙套装和几何布景；保留完整构图与每图中英文原创解读、摄影师、原页和许可链接。新增原图短边至少2333像素，网页使用640/1280/2560宽度WebP，36个新增资源共17,468,606字节，可点图打开2560宽大图。

本轮227页全站检查、19项维护回归、110项前端断言与两次构建一致性通过，54个摄影WebP全部完整解码和摘要核验；404像素总览及三个详情均无横向溢出，800/1280像素代表页面与新增图片大图入口已检查。既有6张摄影、三张4K截图、4组创作者入口、全部商品/年鉴数据及349个现有图片文件保持。记录见 `reports/style-photography-expansion-validation.json`，18图一览见 `reports/style-photography-expansion-contact.jpg`。

本轮内容提交 `ea0e3a861deb3efa87e166585043e26c478da73e` 已通过GitHub Pages构建，全部 **297个公开页面、摄影资源及本轮变更文件** 与本地逐字节一致，详见 `reports/style-photography-expansion-deployment.json`。

2026-10-28 导航栏目统一命名为 **穿搭灵感**，同步首页、页脚、面包屑和搜索结果；浏览器英文标题继续使用 **The Style Atlas**。以造型、摄影和品牌作品组织栏目入口。全站227页检查及19项维护回归、110项前端断言通过，桌面与手机菜单已预览，见 `reports/style-label-validation.json`。

2026-10-28 新增 **女性风格指南 / The Style Atlas**：`womens-style.html`，包含 **Mob Wife（复古强势风）、Napoleon Core（拿破仑风）、千金风** 三个独立详情页。参考不爱吃榴莲的Nana于2026-09-30发布的《请选择Queen B下班风格》（BV1WUao6UEBa，约64秒）。基于实际关键帧与画面标签整理 **9条带时间点的观察、9组品牌对应与9件本站搭配推荐**；13个可读官方设计来源为具体剪裁、扣饰、珠链、套装与手袋特征提供依据。品牌对应属于编辑判断，没有把推荐款式写成视频同款，也没有采纳视频未经核实的媒体趋势判断。

初版三张引用画面分别取自00:09、00:19、00:37，保留作者水印与原视频入口，合计 **82,068字节**（同日高清升级已替换当前展示，见下）；原视频及完整台词未放入网站。品牌对应覆盖Gucci、Versace、Fendi、Dior、Chanel与Van Cleef & Arpels，拿破仑风另提供Balmain军官扣外套的官方延伸阅读；它不是本站新增商品。已有商品的具体型号、美元价格、历史/快照口径和实际日期完整保留。原有 **156条单品及年鉴记录、40品牌、316次图库展示** 均保持；全站现为 **227页HTML**。

入口加入首页、主导航、页脚，相关品牌与九件单品有风格回链。站内搜索新增“穿搭”类型，支持中英文风格名称与关键词。通过 **18项维护回归、98项前端断言、全站静态页面/链接/资源检查、两次构建一致性**；另在实际浏览器检查404像素窄屏的栏目、三详情及搜索，800/1280像素检查拿破仑页布局与导航，无横向溢出，手机菜单和搜索正常。属于代表页面预览，不是所有手机硬件或浏览器的穷尽兼容测试。记录见 `reports/womens-style-validation.json`；内容提交 `2f8c49d10e0df46ec2b9bee60319fe079f086751` 已完成GitHub Pages构建，全部 **235个本轮公开页面与运行/图片资源** 均与本地逐字节一致，见 `reports/womens-style-deployment-validation.json`。

2026-10-28 **高清截图与摄影灵感升级**：按用户授权，复用其已登录的哔哩哔哩标签，在同一视频中明确选择最高“4K超高清”档（quality120），播放器实际解码 **2880×2160**。00:09、00:19、00:37三张原生PNG截图共 **15,119,022字节**，保留完整画面与作者水印；详情可点击查看PNG。页面使用960/1440/2880宽度的WebP响应式图，避免将360p图拉大；没有AI放大、镜像或生成式改写，账号Cookie、标识与媒体签名URL均未导出或发布。

新增 **6张Pexels许可的高清摄影**，每种风格两张，分别展示纯色影棚、石墙建筑、罗马夕照、浅色剪裁、雕塑空间与玻璃建筑。原图尺寸2667×4000至4912×7360，另有5753×3828横构图；页面保留摄影师署名、原页、许可入口和中英文原创构图解读，640/1280/2560宽度按需加载，点图可放大。另有 **4组创作者/摄影作品入口**：Leonie Hanne两组、Tamara Kalinic、Suffo Moncloa×Balmain。版权保留的作者/品牌图片只链接原作，未上传作通用装饰；摄影素材没有被写成已确认奢侈品型号或视频同款。

本轮仍为 **227页HTML、40品牌、156条商品/年鉴、316次产品图库展示**，商品数据和美元报价日期、年度选集及截止日逐字节保留。19项维护回归、110项前端断言、全站静态链接/资源/图像尺寸与摘要、两次构建一致性通过；浏览器核验404/800/1280像素布局。图源证据见 `tools/research/style-photography-evidence.json`、`tools/research/womens-style-video-evidence.json`，本轮验收见 `reports/style-media-validation.json`。四个女性风格页面的浏览器标题继续为英文。

内容提交 `21bb08ad0d734c9a2b1f15c25483d1f3b058a0ec` 已完成GitHub Pages构建，全部 **274个本轮公开页面、运行/图片资源与来源/验收文件** 均与本地逐字节一致，发布记录见 `reports/style-media-deployment-validation.json`。

2026-10-27 新增独立 **香氛品牌 / The Perfumery Edit** 栏目：`perfumery.html`，首页、主导航、页脚与香水品类均可进入。首期五家：**Diptyque、Le Labo、Byredo、Maison Francis Kurkdjian、Jo Malone London**，各配一份品牌档案与一款具体容量、浓度的香水。代表作分别为 **Tam Dao EDP 75 ml US$260、Santal 33 EDP 100 ml US$348、Bal d’Afrique EDP 100 ml US$330、Baccarat Rouge 540 EDP 70 ml US$360、Wood Sage & Sea Salt Cologne 100 ml US$175**。前面三款为官网当前结构化美元报价，后面两款保留官方美国页快照口径；Baccarat 官网 USD 报价另对晶红作交叉核对，Jo Malone 加拿大资料仅核对型号与图片，不使用加币价格。

新增 **12 张真实摄影、5 个香水图库与6份品牌档案**，其中 Baccarat 为创作合作品牌，不作为第六家香水专门品牌。每款至少两张不同原始照片，Tam Dao 与 Santal 33 各三张；图片包括背面、喷头、俯拍、手持与原始包装，分别如实标注。新增图片共 **1,272,432 字节**；现为 **156 个图库、316 次图片展示、40 品牌、223 页 HTML**。原有 151 条商品与三类年鉴对象及截止日逐字段保留，未给旧商品推进日期。

本次通过 **15 项维护回归、78 项前端行为断言、全站静态链接/资源检查与两次构建一致性**。新图已逐张完整像素解码并目视核对；未作真实浏览器或手机布局视觉复测。记录见 `reports/perfumery-validation.json`，内容提交 `04d7bee9b54d3c4b70756ab9aa6794228d1b5d2e` 已完成 GitHub Pages 构建，全部 **240 个本轮公开页面及运行/图片资源** 均与本地逐字节一致，见 `reports/perfumery-deployment-validation.json`。

2026-10-27 核实摩奈 Hôtel Moynat 70 cm 真丝方巾 **C30663-0001 / variant 59928339710297** 的美国官网状态已由线上暂不可售变为核验时可售，价格仍为 **US$400**。当前详情已改为带日期的可售说明；2026-10-24 的不可售记录保留为历史快照。只更新这一型号实际复核的报价与库存证据，其余 150 条商品、全部照片、三类年鉴及截止日保持原样。

2026-10-27 更新已通过 211 页检查、13 项维护回归和 66 项前端行为断言；216 个公开页面与运行资源均与本地逐字节一致。记录见 `reports/daily-update-2026-10-27.json`、`reports/daily-deployment-2026-10-27.json`。

2026-10-26 新增 **Chrome Hearts / 克罗心六款经典银饰精选**：Baby Fat 十字吊坠、Dagger 匕首吊坠、Vine Dagger Dog Tag（含 30 英寸球链）、Cemetery Cross 戒指、CH Forever 戒指、7 英寸 Paper Chain 手链。新增 **14 张不同视角实物照片，共 542,592 字节**；每款至少两图，Baby Fat 与 Dog Tag 各三图。首页、项链与首饰页提供克罗心入口，品牌图鉴与中英文搜索同步收录。六款全部为明确署名商家的美元转售挂牌参考，保留具体商品成色与包含物说明，不宣称官方定价、销量名次或限量发行。现为 **151 个实物图库、304 次照片展示、34 品牌、211 页 HTML**，原有 145 条商品及三类年度对象逐字段保留。

Chrome Hearts 更新已通过 211 页静态检查、13 项维护回归与 66 项前端行为断言；全部 230 个本轮公开页面及相关资源与本地逐字节一致。记录见 `reports/chrome-hearts-validation.json`、`reports/chrome-hearts-deployment-validation.json`。

2026-10-24 新增 Hôtel Moynat 棕色 Hobo 包（CI3625-0760，US$2,550）与 70 cm 多色真丝方巾（C30663-0001，US$400；官网当前显示线上暂不可售），并补齐摩奈品牌档案。两款均保留英文介绍、具体材质、尺寸、官方美元价格及不同视角实物照片。它们属于限定联名胶囊，官方未公布生产数量；10 月 23 日为新闻发布日期，未写成首次发售日期。现为 **145 个双视角单品页、290 次照片展示、33 个品牌档案与 204 页 HTML**。原有 143 条商品、三类年度选集及证据截止日保持原样。四张新照片采用完整画面 WebP，共 726,784 字节（约 710 KiB），原始下载摘要和转换方式单独留存。

2026-10-23 补齐全站 **143 个单品详情页的双视角实物图库**，共 286 次照片展示；新增 **129 个独立原图文件**（约 14.51 MiB）。具体商品保留原图并增加侧面、背面、佩戴、内部或不同拍摄角度的细节图；28 个经典系列词条以两张实物照片展示明确标注的代表型号。跨年份相同型号复用已核验图源。详情页支持缩略图、方向键/Home/End，关闭脚本时两图均可阅读，点大图可打开原尺寸本地照片。

2026-10-24 发布已通过全部 204 页检查、11 项维护回归与 58 项前端行为断言；GitHub Pages 公开的 342 个页面与相关资源均与本地逐字节一致。每日资料和发布验收分别见 `reports/daily-update-2026-10-24.json`、`reports/daily-deployment-2026-10-24.json`。

图库来源单独保存在 `tools/research/product-views-*.json`，由 `tools/product_gallery.py` 按单品 ID 读取，不覆盖价格、年份证据或商品核验日期。新增或替换商品必须同步提供匹配型号的第二张照片；经典家族须说明具体代表型号。原始商家未重复制造商编号的两条档案联名照片，图注明确说明以独有联名设计匹配。校验器检查全目录覆盖、型号、尺寸、署名、来源、重复文件与无脚本访问；实际像素解码另记录在 `reports/gallery-image-validation.json`。

## 目录

```
index.html / about.html / brands.html / search.html / 404.html
womens-style.html / style/   女性风格栏目与三篇指南
perfumery.html   香氛品牌专题（保留六品类体系）
bags-by-year.html / necklaces-by-year.html / jewelry-by-year.html
                2022–2026 包袋、项链与首饰年份页
brand/          品牌页
cat/            六品类聚合页
item/           单品词典
mag/            杂志长文
assets/css/     唯一主样式 main.css
assets/js/      data.js、render.js、main.js
assets/img/     原创概念插画；products/、bag-years/、jewel-years/ 与 views/ 为实物照片
assets/fonts/   本地字体和对应 OFL 许可证
tools/          可选的内容维护脚本与可编辑数据
tools/research/ 实物商品与三类年度选集的来源、价格证据与图片权利记录
reports/        验收记录、页面清单、商品来源清单和预览截图
```

## 如何新增一条数据（三行指南）

1. 在 `tools/content.json` 相应的 `brands`、`items` 或 `articles` 数组中复制一条对象，填写唯一 `id` 和正文；单品的 `brand` 必须对应品牌档案，品牌联名另填 `collaboratorBrands`。品牌的 `classicItems` 保留人工精选词条，全部款式关联由生成器自动计算。
2. 将对应的封面保存到 `assets/img/`，文章填写 `cover`；实物单品填写 `image`、固有宽高、`imageSource`、`imageCredit` 与权利说明。经典词条与其他商品的详情图库维护于 `tools/research/product-views-*.json`，每条须提供具体代表型号及两张实物照片；经典封面由 `tools/classic_covers.py` 选取该词条图库的第一张，须为短边至少700像素且与其他词条不重复的照片。显示比例在该模块调整，原图和详情图库保留完整画面。
3. 在本目录运行 `python3 tools/generate.py`，再运行 `python3 tools/validate.py`，完成后双击 `index.html` 查看。

2026-11-08 将导航「香氛品牌」扩为 **香氛与美妆 / Perfumery & Beauty**，保留原网址与五家香氛主体，在页面底部增加小型「口红，先看价格」速览。仅选五个品牌的正装消费样本：Dior Rouge Dior US$50、Gucci Rouge à Lèvres Mat US$50、Prada Monochrome Soft Matte US$50、CHANEL ROUGE ALLURE US$53、Hermès Rouge Hermès Matte US$86；对应 Prada / Hermès 膏芯分别 US$40 / US$56。均为未含税的美国官网参考快照，逐项提供来源与复核日期；样本跨度不表示全市场均价或品牌全线价格范围。补充装、套装与正装分别说明，未建立口红单品图库或第七商品品类，原有商品、照片、年度档案及其日期保持原样。手机宽度采用纵向布局；本轮验证为静态检查和 Node 前端行为验证。

本轮通过 **21 项维护回归、111 项前端行为断言、235 页静态检查及两次构建一致性**。内容提交 `8cde34b6a1e109f70f45bfc015695ff4ac06be6f` 的 244 个变更公开文件已逐字节核对一致，验收记录见 `reports/lipstick-price-guide-2026-11-08.json`。

2026-11-08 为口红速览补齐 **5 张对应款式的实物图**，改为紧凑的款式价格卡片：Dior 743 Rouge Zinnia、Gucci 509 Rosso Ancora、Prada B106 Caramel、CHANEL 212 Caractère、Hermès 23 Beige Doblis。每张卡片可查看外壳、膏体、简短款式说明及原有美元报价，图片可点击放大。CHANEL、Prada、Hermès 使用官方图，Dior 与 Gucci 官网图访问受限，分别采用 Heinemann、Harrods 的同色号商品图并标注来源；价格来源仍为美国品牌官网。五图合计137,754字节，保留完整下载画面、透明度，不作生成式改图或本地放大；Dior原图395×527，其余短边至少922像素。部分官方图留白较多，以网页图片窗口居中展示，点击可看完整图。数据源新增图片、原始宽高、图片核验日期和署名；下载摘要与型号证据在 `tools/research/lipstick-photos-2026-11-08.json`。原有价格、复核日期、商品目录与年度档案保持不变。

本次口红图片补充通过 **21 项维护回归、111 项前端行为断言、235 页静态检查及两次构建一致性**。图片内容提交 `307058e54ffd452dfa42a6d9883c6f9610b81ca3` 的 248 个变更公开文件已逐字节核对一致，验收记录见 `reports/lipstick-photos-2026-11-08.json`。

2026-11-08 按用户要求将口红卡片扩到 **20 款 / 7 个品牌**，移除两条膏芯报价，页面只保留正装价格。Dior 4 款、Gucci 3 款、Prada 4 款、CHANEL 1 款、Hermès 4 款、YSL Beauté 1 款、Byredo 3 款，涵盖缎光、丝绒、哑光、轻透及亮泽等不同系列与具体色号；样本官网参考价为 **US$48–86，未含税**。新增15张实物图，配款式说明、来源、价格复核日期和7个品牌快捷跳转，原五张图片及其正装报价保留。新增报价逐项来自美国官网的具体型号/色号页面或结构化变体记录，不作为结账价格或全品牌价格区间。官网图之外，Dior、Gucci 的部分图片来自署名链接的同参考编号零售商页面。全部20张图已检查包装与所列款式，并可点击看完整原图；Dior所获原图仍为395×527，不作放大或生成式修改。原有六品类、40个品牌图鉴、年度档案与复核日期不变。本轮浏览器库存读取未成功，没有打开标签；不宣称完成浏览器布局验收。

本次20款扩充通过 **21 项维护回归、111 项前端行为断言、235 页静态检查及两次构建一致性**。内容提交 `8cb11109eddef3f0eda3d6862b93a8c4b4123de5` 的 259 个公开文件（含全部235个HTML）已逐字节核对一致，GitHub Pages构建成功；验收记录见 `reports/lipstick-20-2026-11-08.json`。

2026-11-08 按包装设计重新整理口红速览：**20种容器 / 12个品牌**，把此前11张同壳色号或妆效卡并回代表款，仅在可展开的文字中列示；不再用不同膏体颜色重复计数。新增11张容器照片，选入双镜盒、雕花管、铆钉管、弧形管以及粗细比例不同的方管。每张卡片突出容器名称与外壳细节，保留图示参考色号及完整正装美元价。Guerlain Rouge G 的 US$87 为图示 L’Art Déco 外壳与510缎光膏体的官方分售金额合计，页面明确注明，仅显示完整组合总价。新增 Guerlain、Tom Ford、Valentino、Christian Louboutin 四家图鉴，分别引用其官方或品牌母公司历史；口红引用单独计数并链接，不计入核心商品或年度年鉴。来源与合并前11条完整色号记录保存在 `tools/research/lipstick-packaging-evidence-2026-11-08.json`，原有图片保留。本轮逐图核对容器，未打开浏览器标签，不宣称浏览器视口验收。

本次容器选集修正通过 **21 项维护回归、111 项前端行为断言、239 页静态检查及两次构建一致性**。内容提交 `ca4b4952afdbc63bdd587a1154470e26925b89c3` 的 267 个公开文件（含全部239个HTML）已逐字节核对一致，GitHub Pages构建成功；验收记录见 `reports/lipstick-containers-2026-11-08.json`。

口红参考资料维护于 `tools/research/lipstick-prices.json`，当前为 20 款具体正装，只展示正装美元报价，不展示膏芯报价；同一品牌只以容器设计有差异的版本分卡，同壳色号或妆效写入 `colourAlternatives`；`id`、品牌内参考编号与 `packagingId` 必须唯一。每项保留精确参考编号、美国官方来源、USD、包装类型、价格口径和实际复核日期；由 `tools/perfumery.py` 生成。后续香水轮换维护时可顺带复核，遇到地区跳转或反爬保留原价与日期。原品牌图鉴可直接进入，口红样本不计入香水九款上限，也不混入香水年鉴。

## 每日更新与代码核验

已在当前聊天创建每日任务“**MuseLux 每日更新与代码核验**”，北京时间每天 **09:00** 执行。此任务通过本地 Codex 桌面应用运行，届时电脑需要开机、应用保持运行且项目文件夹可访问；公开网站的日常访问不依赖电脑开机。

2026-10-23 日更补入 Hublot Classic Fusion Tributo 白金 38 mm 腕表及宇舶品牌档案，保留全部已有单品。官网索引美元参考为 US$30,900，实物照片同时展示两种金色，白金报价对应左侧腕表；图注与规格分别注明。LVMH 10 月 21 日文章为新闻发布日期，不作首次发售日期推断。

2026-11-11 复核 FASHIONPHILE 的克罗心 Cemetery Cross 银戒指（商家编号1962167，美码11／EU65）：商家页面快照显示当前挂牌 US$2,800，对照价 US$2,950，成色仍标为 Excellent。已更新这一件商品的二手挂牌参考、价格日期和快照说明，并在 `priceHistory` 保留2026-10-26的 US$2,950 报价。它不代表克罗心官方零售价；当前产品JSON请求被429限流，已停手，页面明确提示以商家最新价格与库存为准。其余商品、原图及全部年度档案和截止日保持不变，证据见 `tools/research/price-review-2026-11-11.json`。

本次2026-11-11调价更新通过 **21 项维护回归、111 项前端断言、239 页静态检查与两次构建一致性**。内容提交 `228f27c1b23e050be7650ed66637cc9f2236535c` 的 247 个公开文件（含全部239个HTML）已逐字节核对一致，Pages构建成功，验收见 `reports/maintenance-2026-11-11.json`。

2026-11-19 复核 Prada Printed Silk Twill Scarf 55（浅色款，型号 `1FF004_2DTP_F0V4C`）：美国官网原始 Product JSON-LD 与页面显示的零售参考价为 **US$360**，原 2026-10-19 的 **US$350** 观察值保存在 `priceHistory`。官网对该具体型号标为线上缺货；报价不代表可购买库存或结账承诺。仅更新这件商品的价格、实际复核日期及对应缺货说明，不推进年度档案截止日。证据见 `tools/research/price-review-2026-11-19.json`。 本轮通过24项维护回归、128项前端断言、240页静态检查与两次构建一致性；验收见 `reports/maintenance-2026-11-19.json`。

2026-11-21 复核 Miu Miu 黑色 Wander Matelassé 羊皮腋下包（型号 `5BC125_AN88_F0002_V_OOY`）：美国官网原始 Product JSON-LD 与页面确认零售参考价为 **US$3,070**，原 2026-10-29 的 **US$2,950** 观察值保存在 `priceHistory`。仅更新这件商品的价格及实际复核日期，保留图片、款式资料与年度档案截止日；报价不代表结账价格或库存承诺。证据见 `tools/research/price-review-2026-11-21.json`。 本轮通过24项维护回归、128项前端断言、240页静态检查与两次构建一致性；验收见 `reports/maintenance-2026-11-21.json`。

2026-11-30 复核 FASHIONPHILE 的克罗心 Cemetery Cross 银戒指（商家编号 `1962167`，US11／EU65）：同一商品页面显示促销二手参考 **US$2,655**、对照价 **US$2,950**，并宣传 **CYBER10** 活动代码；成色仍为 Excellent，注明轻微划痕。网站记录页面展示金额，不再叠算优惠；活动资格、最终结账金额与库存以商家为准。原 2026-11-11 的 **US$2,800** 和 2026-10-26 的 **US$2,950** 观察值均保留在 `priceHistory`。报价卡片、详情和穿搭推荐沿用同一活动说明；仅更新这一件商品及真实复核日期，保留原图片、其他商品和全部年鉴截止日。证据见 `tools/research/price-review-2026-11-30.json`。

2026-12-01 再次复核同一枚 FASHIONPHILE Cemetery Cross 戒指（编号 `1962167`）：页面仍显示 **US$2,655**、对照价 **US$2,950** 和 10% off，但当前可读商品页已不再出现 **CYBER10** 宣传。当前报价旁改为商家展示折扣参考的说明，11 月 30 日含代码的完整观察保留在 `priceHistory`；具体活动资格与最终结账以商家为准。金额和原图不变，只有这一件商品的实际复核日期及说明更新，证据见 `tools/research/price-review-2026-12-01.json`。

2026-12-06（洛杉矶当地日期；UTC 抓取为 12 月 7 日）复核 Fendi 烟草棕 FF 提花 Baguette（型号 `8BR600AFPMF1GL7`）：美国官网商品页读取快照显示 **US$4,000**，原 2026-10-19 的 **US$3,900** 及当时快照说明保存在 `priceHistory`。读取器将本次快照标为当日抓取，直接 HTML 请求超时后未重试，因此沿用 `official-snapshot` 口径，不作结账价格、库存或改价发生日期承诺。仅更新这一款的当前参考价与实际复核日期，保留原图、其他商品及全部历史年鉴和截止日。证据见 `tools/research/price-review-2026-12-06.json`。

本次 Fendi 参考价更新通过 **25 项维护回归、128 项前端断言、240 页静态检查与两次构建一致性**。内容提交 `083bc34190ab4e15795e63a85f33178d419028b2` 的 **249 个变更公开文件**已逐字节核对一致，GitHub Pages 构建成功；验收见 `reports/maintenance-2026-12-06.json`。

2026-12-15 核对手表官方目录与商品页后，刷新 Hublot Classic Fusion Tributo White Gold 38 mm（262.WX.6870.RX.MDM）的美国官方参考价复核：仍为 **US$30,900**，税费及库存以品牌确认为准。未改款式与图片。Rolex 2026 新品页列出多款新型号及美元标价；“New model”不等于热门排名或限量，且手表栏目已有五款达到现有上限，因此未新增产品或改动年鉴。通过25项维护回归、150项前端断言、7项本地化契约、484页静态验证和两次可复现构建。验收见 `reports/maintenance-2026-12-15.json`。

2026-12-16 新增 Byredo Havana Tonka Perfume Extract，70 ml，型号 `0065207005`。Byredo 美国商品页列出香水精粹、Night Veils 系列、**US$465** 并返回有货状态；页面未说明精确上市年份或调香师，因此不作推断。保存并检查两张不同构图的品牌原图，中文详情另行翻译；香氛栏上限由 9 调至 10，未替换任何原有款式。年鉴选择与 2026-10-19 证据截止日未变。整站默认英文的中英文静态页面与语言切换已覆盖 243 组页面：包袋、单品、品牌、年鉴与文章均可切换，中文页面位于 `/zh/`。通过25项维护回归、150项前端断言、7项本地化契约、486页静态验证及两次可复现构建。提交 `4a39230bfcb659fcb896fcdf810af1e2c9ada7d8` 的 506 个变更文件均与公开站点逐字节一致，GitHub Pages 构建成功。来源与验收见 `tools/research/byredo-havana-tonka-2026-12-16-evidence.json`、`reports/maintenance-2026-12-16.json` 和 `reports/public-verification-2026-12-16.json`。

2026-12-14 新增 Bulgari B.zero1 Gold & Steel Ring 四环戒指，编号 AN860830。宝格丽美国珠宝与 B.zero1 列表将该型号标为 New，显示 **US$2,060（税前）**；官方单品说明为 18K 黄金与精钢，并提示钢材并非完全无镍。加入官方独立商品图与上手照片；不推断首发日期、库存或限量，也不改年度入选与证据截止日。通过25项维护回归、150项前端断言、7项本地化契约、484页静态验证及两次可复现构建。验收见 `reports/maintenance-2026-12-14.json`。

2026-12-13 新增 Tiffany & Co. Return to Tiffany® Mini Heart Tag Pendant 纯银项链。Tiffany 美国官网新品目录标为 New，具体商品页显示 **US$250**、16–18 英寸可调节链、0.5 英寸迷你吊牌；保留页面同时列出的两个 SKU，不擅自指定哪一个对应图中变体。添加官方商品图与上身视角，品牌图鉴、2022–2025 档案和 2026 年四款热门／两款限定选择不变。通过25项维护回归、150项前端断言、7项本地化契约、482页静态验证和两次可复现构建；GitHub Pages 上495个受影响公开文件逐字节匹配内容提交。验收见 `reports/maintenance-2026-12-13.json` 与 `reports/public-verification-2026-12-13.json`。

每天从品牌官网、官方新闻等一手资料检查六品类，轮换重点品类并优先处理发生变化或失效的来源。有可靠更新才修改商品、美元参考价、限定资料或品牌档案，不为凑每日更新重写内容。限量与限定联名分别标注，历史报价与当前报价分开；2022–2025 年保留档案语境，2026 年每类仍为四款热门加两款特别版。

只有实际核实后才修改来源记录的 `checkedAt`，合并器保留逐条日期；栏目总日期取真实记录中的最大日期。2026 年新增入选证据时，在对应研究文件的年份记录中明确修改 `cutoff`，不能只改价格日期来推进收录范围。历史年度可以引用后来发布的官方年度回顾，资料发布日期仍须不晚于实际核验日期。14 条珠宝记录曾被合并器统一标为 10 月 20 日，现已恢复到原始研究记录的实际 10 月 19 日。

女性风格内容维护于 `tools/womens_styles.json`，由 `tools/womens_styles.py` 生成栏目与详情。视频来源及抽帧摘要在 `tools/research/womens-style-video-evidence.json`，品牌设计证据在 `womens-style-brand-evidence.json`。新指南不修改六品类与产品目录；推荐引用既有精确产品ID，换款或退休商品时同步调整引用。视频标签、可见细节、官方设计事实和编辑匹配理由分别保留，不能把系列文案合并成某一件衣服的全部特征，也不凭画面鉴定材质、价格或同款。

包袋新增七款维护于 `tools/research/bag-edit-expansion.json`，第二视角在 `product-views-bag-edit.json`，原始尺寸、下载摘要、转换和价格证据在 `bag-edit-expansion-evidence.json`。这组是当前Style Edit选品，与同型号的历史年鉴记录分开维护；不得为更新现价而改写历史报价或年度截止日。包袋上限12；项链与香氛上限9，首饰上限8，其余品类沿用现有边界。

香氛品牌选品与栏目文案维护于 `tools/perfumery.json`，商品源为 `tools/research/perfumery-products.json`，品牌源为 `brand-expansion-g.json`，图库源为 `product-views-perfumery.json`，原始图片摘要与来源记录见 `perfumery-evidence.json`。新增香氛仍属于 `fragrance`，不建立第七品类；香水总上限 10，栏目每期 3–5 家。Baccarat 通过 `collaboratorBrands` 关联，当前常规 EDP 不引用早期编号版本的限量身份。

Chrome Hearts 活跃商品源为 `tools/research/chrome-hearts-products.json`，图库源为 `tools/research/product-views-chrome-hearts.json`；另两份 `chrome-hearts-necklaces.json` / `chrome-hearts-jewelry.json` 保留原始分组研究与导出记录，不直接用于日常合并。转售记录须包含 `sellerName`、`itemCondition`、`listingReference`、`priceAsOf`、`availabilityEn`，采用 `priceStatus: resale-ask`；商家挂牌编号不能写成制造商 SKU。`tools/style_policy.py` 统一价格类型与扩展数量范围，卡片、详情与搜索均保留转售口径。

修改研究记录后，按需要运行 `tools/apply_style_edit.py`、`tools/apply_bag_yearbook.py`、`tools/apply_jewel_yearbooks.py`，再运行 `tools/apply_brand_catalog.py`。不要重新播种内容。替换实物款式会同步清理旧的品牌精选引用；生成器仅移除上一份页面清单中已经退休的 HTML，不删除清单外的自有文件。

发布前统一执行：

```bash
python3 tools/check_site.py
```

此命令使用 Python 标准库和 Node.js，无额外软件包。它运行维护回归测试、实际前端脚本的行为检查、语法检查、两次构建一致性、页面清单、品牌关系、JSON-LD、搜索数据与资源摘要核对，并生成 `reports/code-check-validation.json`。失败时停止发布。浏览网站仍无需 Python 或 Node.js。

只提交本轮自己的、具有实质内容变化或代码修复的文件，保留用户改动。通过检查后推送现有 GitHub main，确认 Pages 构建与受影响的公开文件，再更新验收记录及完整压缩包。无可靠变化时不改日期、不作空提交；网络或来源访问受阻时保留原报价与实际日期，不把访问失败写成下架。

维护脚本只使用 Python 标准库。网站的**浏览与运行不需要 Python**。`seed_content.py` 是初次内容的备份，维护现有内容时直接修改 `content.json`，不要运行 seed 脚本覆盖自己的编辑。`draw_assets.py` 用于重新绘制原始插画，会覆盖同名 SVG；替换图片后不要运行它覆盖新素材。

## 数据脚本与 80 KB 预算

运行时搜索与筛选所需字段由普通 `<script src="assets/js/data.js">` 提供，没有 ES Modules，也没有 fetch 本地 JSON。完整故事、规格与来源已预渲染到 HTML；数据脚本只发送搜索字段，并编码成 gzip + Base64，用浏览器内置 `DecompressionStream` 在内存中解码。运行时 JavaScript 总体积由校验器控制在 80 KiB 以内，当前体积见 `reports/static-validation.json`。

解码完成后得到 `window.MUSELUX_DATA`，`window.MUSELUX_READY` 是对应 Promise。Chrome / Edge 80+、Safari 16.4+ 支持所需的原生能力；目标为最新两个大版本。页面正文已经预渲染，数据只为搜索和筛选提供增强。所有外部来源链接都是普通阅读入口，首屏和站内交互不请求网络。

## 图片与字体替换

SVG 表达的是概念、轮廓与阅读气氛，不代表产品实际外观，不能用于真伪判断。The Style Edit 的46张首图照片来自所列品牌的官方商品图片、集团新闻图及明确署名的转售商家实物图库，未经过生成式改绘；颜色、型号与图源一同记录于 `tools/research/` 和 `reports/product-sources.json`。年度照片的来源与权利记录分别见 `reports/bag-yearbook-sources.json` 和 `reports/jewel-yearbook-sources.json`。照片版权归品牌或相应权利人；公开可见和署名本身不等于开放许可，本站不宣称品牌授权或合作。后续替换请保留来源和权利依据。

替换图片后保留宽高信息与描述性 alt；如改变文件名，请同步修改内容数据或生成模板。经典词条当前使用 `tools/classic_covers.py` 的实物封面；`tools/draw_assets.py` 仅保留旧版概念插画，不能用于恢复当前词条封面。12 张杂志封面由 `tools/draw_journal_covers.py` 独立维护。

Oswald 和 Raleway 已本地保存，附 SIL Open Font License。中文标题优先使用 Noto Serif SC，未安装时回退到 macOS 宋体 / STSong / SimSun / serif；正文使用系统中文字体。无需连接 Google Fonts 服务。

## 杂志专题封面

12 篇文章各有独立构图，保存在 `assets/img/journal/`：选包生活清单、双包结构比较、五种珠宝符号、贝壳与珍珠、三种金属切面、皮革样片、流动丝巾、Vintage 档案、放大表盘、收纳养护静物、三种礼物包装和香气试纸。保留共同的字体与刊物标识，主体、配色和叙事随文章变化。插画为原创概念视觉，实物商品照片继续单独署名。

修改封面构图后执行 `python3 tools/draw_journal_covers.py`，再生成和校验网站；此脚本只更新 12 张文章封面及对应 `cover` / `coverAlt` / `coverScene` 字段。基础插画生成器也调用同一封面模块，避免后续重新生成时退回重复双环。正文页完整显示 3:2 画面，CSS 与脚本 URL 使用内容摘要，更新后浏览器可取得新资源。

## 内容边界与参考资料

品牌历史和材料资料在关于页与文章末尾提供官方或专业机构阅读入口。编辑建议与历史资料分开理解。Lady Dior 的初创年份在不同官方页面有 1994 / 1995 两种表述，词条保留此差异，并明确 1995 年赠予戴安娜王妃的传播节点。

The Style Edit 采用 **USD 并逐款标注价格口径**：原有 27 款为具体型号的美国零售参考；新增 6 款 Chrome Hearts 为图中具体商品的商家转售挂牌价，明确标注成色、尺码、含链情况与观察日期，不是品牌官方零售价。初始 24 款的来源核对日为 2026-10-19，其中 16 款有当日官方商品页证据，8 款使用标注时效的官方页面快照；后续新增 Hublot 与两款 Moynat 分别保留各自实际核验日期和价格口径。快照说明直接显示在对应卡片和详情中。价格不是库存或结算承诺；请通过详情页官方链接确认最新价格。原人民币区间已从页面移除，未用汇率换算替代。

更新这批商品记录时，先修改 `tools/research/*.json`，运行 `python3 tools/apply_style_edit.py` 合并到 `content.json`，再运行生成与校验脚本。合并器可重复运行，不访问网络、不重新下载图片、不换算货币；原始采集限制仍保留在研究文件中。

年度包袋由 `tools/research/bag-years-*.json` 维护，运行 `python3 tools/apply_bag_yearbook.py` 合并。每年四款热门是依据当年 Lyst 季度需求信号与有日期的时尚报道形成的编辑精选，来源排名保留其原始时期，不是统一的全球年度销量榜。具体照片可能展示该热门包型的后续配色或材质版本，详情明确记录图中型号；限量/限定照片对应所述特别版本。

限量类型分别标注编号版、明确限量版和季节限定系列。季节限定不等于品牌公布固定生产数量。美元价格明确区分当前美国零售参考、发布期价格、报道价格、注明日期的拍卖结果/二手挂牌和未公开报价；没有将转售挂牌价写成原始零售价。2026 年收录截止日为 2026-10-19。

项链与首饰年度数据由 `tools/research/jewel-years-*.json` 维护，运行 `python3 tools/apply_jewel_yearbooks.py` 合并后，再运行生成器与校验器。合并过程保留原有核心商品、包袋年鉴及其他栏目，`reports/jewel-yearbook-sources.json` 汇总新增 60 条的来源与版本证据。当前美国商品参考价格可在 2026-10-20 复核；2026 年入选证据范围仍截至 2026-10-19，二者在详情页分别显示。

`reports/bag-yearbook-sources.json` 保存 30 条年度记录的入选来源、价格依据与版本证明。新增品牌资料保存在 `tools/research/brand-expansion-*.json`，通过 `python3 tools/apply_brand_catalog.py` 合并；新增品牌须先合并档案，再合并相应实物款式。`tools/brand_catalog.py` 每次生成时重新关联核心单品与三类年鉴，自动更新数量、品类和中英文搜索别名；发现没有品牌档案的单品会停止生成，避免再次遗漏。此前 142 条记录及 150 条品牌关联的历史验收见 `reports/brand-catalog-validation.json`；当前 164 条记录及 173 条关联见 `reports/static-validation.json`。

The Row 的成立年份采用现行官网的 2005 年，并保留 CFDA 使用 2006 年的口径差异；Alaïa 区分母公司采用的 1964 年巴黎工作室起点与基金会所记的 1983 年品牌及巴黎首秀阶段，说明直接显示在品牌页。

固定免责声明：MuseLux 是个人兴趣驱动的非商业内容项目，所有品牌名称与产品名称的权利归其权利人所有；价格信息仅为整理时的公开参考，请以品牌官方渠道为准。

订阅框仅演示输入校验与行内确认，不保存邮箱，也不发送邮件。不存在购物车、下单、支付或账号功能。

## 检查与预览

可运行 `python3 tools/validate.py` 检查全部页面、链接、锚点、图片、内容长度和运行时 JS 体积。初版浏览器验收使用 Chromium；年度包袋及项链/首饰更新按照用户选择执行静态检查；包袋首轮的 29 项 DOM 检查记录单独保留。当前三类年度页使用临时 LinkeDOM 加载实际生成的 HTML 和运行脚本，检查五年份切换、直达链接、键盘操作和分品类年度搜索，结果见 `reports/jewel-yearbook-dom-validation.json`。没有新增浏览器标签或声称完成本轮手机视口视觉复测。完整结果见 `reports/自检报告.md`。

如希望用 HTTP 预览，可在本目录运行 `python3 -m http.server 4173`，访问 `http://localhost:4173/`；这只是可选维护方式。

## GitHub Pages 发布与更新

GitHub Pages 从 `main` 分支的根目录发布，`.nojekyll` 保留原生静态文件；推送后由 GitHub 自动更新网站。网站 URL 与仓库地址配置在 `tools/site.json`，生成器据此生成 canonical、Open Graph URL、站点地图，以及适配嵌套路径的 404 页面。

更新内容后，在本目录执行：

```sh
python3 tools/generate.py
python3 tools/validate.py
git add .
git commit -m "Update MuseLux content"
git push origin main
```

`tools/` 是内容维护源码，GitHub Pages 不执行 Python。网页与数据已生成，访问者只需打开链接。

2026-12-17 复核 Dior Small Lady Dior Bag 黑色 Cannage 羊皮款（型号 `M0618ONGE_M900`）：直接读取美国官网精确商品页，显示 **US$6,200** 与 Add to cart 操作，规格及价格与此前记录相同。仅刷新该款复核日期和来源依据，标为当前页面价格；这不代表结账总额或库存承诺，图片与年鉴未改。证据见 `tools/research/dior-lady-dior-small-2026-12-17-evidence.json`。整站 486 页校验及两次构建一致性通过；验收见 `reports/maintenance-2026-12-17.json`。

2026-12-22 轮换重点品类 **丝巾** 并顺带复核 stale 的 Prada 香氛：
- **Prada Printed Silk Twill Scarf 55**（`1FF004_2DTP_F0V4C`）：直接抓取美国官网 HTML 与 Product JSON-LD，仍为 **US$360（税前）**、`OutOfStock`／线上售罄，原图 SHA-256 与本地一致；仅刷新复核日期和依据，保留 2026-10-19 的 **US$350** 历史记录。
- **Moynat Hôtel Moynat Silk Scarf 70**（`C30663-0001`／variant `59928339710297`）：静态请求 429 后改用单标签浏览器核实美国官网页面，仍为 **US$400（税前）**、`InStock`／`Add to bag` 可见，图片版本未变；仍标注为未公布数量的限定联名胶囊。
- **Prada Paradoxe EDP 90 ml**（`1A1351_2HDZ_F0Z99_P_ML090`）：直接抓取美国官网 HTML 与 Product JSON-LD，仍为 **US$185（税前）**、`InStock`；仅刷新复核日期与依据。
- Dior、Hermès、Gucci 丝巾官网遇 403／DataDome 验证均未重试，Prada Galleria（`1BA896_2CYS_F0002_V_YO0`）重定向至美国首页且未作下架推断；上述商品价格、状态、图片、历史日期与 2022–2026 年鉴／截止日均保持原样。证据见 `tools/research/scarves-review-2026-12-22.json` 与 `tools/research/prada-paradoxe-2026-12-22-evidence.json`。

2026-12-23 轮换重点品类 **包袋** 并优先复查 Prada Galleria 监控条目：
- **Prada Bonnie Medium Leather Bag — Black**（`1BA426_2CYR_F0002_V_MOM`，2026 包袋年鉴）：直接抓取美国官网 HTML 与 Product JSON-LD，官方美元参考价由 2026-10-19 的 **US$3,550** 上调至 **US$3,700（税前）**、`InStock`，原图字节与本地一致；旧报价保留在 `priceHistory`，2026 年鉴入选内容与 `2026-10-19` 证据截止日不变。
- **Alaïa Le Teckel Medium**（`AA1S06033I061999U`）、**Miu Miu Wander**（`5BC125_AN88_F0002_V_OOY`）与 **LOEWE Large Amazona 180**（`A039ASRX02-1100`，Style Edit 与 2026 年鉴）：直接抓取各自美国官网页面，价格仍分别为 **US$3,050**、**US$3,070**（保留 2026-10-29 的 **US$2,950** `priceHistory`）及 **US$5,400**（税前）；刷新复核日期与依据，原图与年鉴截止日不变。
- **Prada Galleria Small Leather Bag — Black**（`1BA896_2CYS_F0002_V_YO0`）仍重定向至 Prada 美国首页；Prada Galleria 专题目录页（`10102US`）当前列示 Small Saffiano（`1BA896_NZV_F0002_V_EOO`）及 Medium 小牛皮（`1BA457_2CYS_F0002_V_YO0`）而未列 `1BA896_2CYS_F0002_V_YO0`。LOEWE Lazy Crab（`A03918MX26-1104`）返回 404，Gucci/Bottega Veneta/Balenciaga/Louis Vuitton 返回 403，Moynat/The Row 返回 429，Fendi 超时；均未重试、未作下架推断并保留原有价格与复核日期。证据见 `tools/research/bags-review-2026-12-23.json`。

2026-12-24 轮换重点品类 **项链** 并复查 Prada Galleria 监控条目：
- **Cartier LOVE pendant — yellow gold**（`B7014200` / `CRB7014200`）：直接抓取美国官网 HTML 与 Product JSON-LD，官方美元参考价仍为 **US$4,300（税前）**、`InStock`，规格（18K 黄金 750/1000、42 cm 链长、23.5 mm 外径）与官网首图 URL 一致；仅刷新复核日期和依据，原图与年鉴截止日不变。
- **Prada Galleria Small Leather Bag — Black**（`1BA896_2CYS_F0002_V_YO0`）仍重定向至 Prada 美国首页，目录页 `10102US` 仍列 `1BA896_NZV_F0002_V_EOO` 与 `1BA457_2CYS_F0002_V_YO0` 而未列 `1BA896_2CYS_F0002_V_YO0`；Tiffany、Bulgari、CHANEL、Swarovski 返回 403，Justin Reed 与 Hamilton Jewelers 返回 429，内置浏览器在无头会话下不可用，均未重试并保留原报价与复核日期。证据见 `tools/research/necklace-review-2026-12-24.json`。

2026-12-26 轮换重点品类 **首饰（jewelry）** 并复查 Prada Galleria 监控条目及静态可读香氛条目：
- 重点品类 `jewelry` 全部 14 条来源（Style Edit 8 条及 2026 首饰年鉴 6 条）静态请求均返回 403 或 429，内置浏览器在无头会话下不可用，均未重试并保留原有报价与复核日期；**Prada Galleria Small Leather Bag — Black**（`1BA896_2CYS_F0002_V_YO0`）仍重定向至 Prada 美国首页，目录页 `10102US` 仍列 `1BA896_NZV_F0002_V_EOO` 与 `1BA457_2CYS_F0002_V_YO0` 而未列 `1BA896_2CYS_F0002_V_YO0`，未作下架推断。
- 顺带核查其余尚未轮换品类时，两款此前在 2026-10-27 复核的静态可读香氛返回 HTTP 200 及完整 ProductGroup JSON-LD：**Le Labo SANTAL 33 Eau de Parfum, 100 ml**（`100PS33100`）仍为 **US$348（税前）**、`InStock`，官网原图 SHA-256 与本地一致；**Byredo Bal d’Afrique Eau de Parfum, 100 ml**（`0065204863`）仍为 **US$330（税前）**、`InStock`，首图 URL 未变。仅刷新这两款香氛的复核日期和依据，其余品类、原图与 2022–2026 年鉴／截止日不变。证据见 `tools/research/jewelry-review-2026-12-26.json`。

2026-12-27 轮换重点品类 **腕表（watches）** 并复查 Prada Galleria 监控条目及静态可读美妆／口红参考条目：
- 重点品类 `watches` 全部 5 条来源（Cartier Tank Must / Santos、Hermès Cape Cod / Heure H、Hublot Classic Fusion Tributo White Gold 38 mm）静态请求均返回 HTTP 403，内置浏览器在无头会话下不可用；未重试并保留原有报价与复核日期（2026-10-19 / 2026-12-15）。**Prada Galleria Small Leather Bag — Black**（`1BA896_2CYS_F0002_V_YO0`）仍重定向至 Prada 美国首页，目录页 `10102US` 仍列 `1BA896_NZV_F0002_V_EOO` 与 `1BA457_2CYS_F0002_V_YO0` 而未列 `1BA896_2CYS_F0002_V_YO0`，未作下架推断。
- 顺带复核此前于 2026-11-08 核验的静态可读口红容器参考时，两款美国官网返回 HTTP 200 及完整 JSON-LD：**Byredo Lipstick Satin — Redolence**（`0065212517`）仍为 **US$60（税前）**、`InStock`，官网原图 SHA-256 与原记录一致；**Prada Monochrome Soft Matte — B106 Caramel**（`1A2002_2IAF_FB106_P_OOO`）仍为 **US$50（税前）**（复核时 JSON-LD 标为 `OutOfStock`），官网原图 SHA-256 与原记录一致。仅刷新这两款口红的复核与图片核对日期及依据，其余商品、口红、润唇膏、原图与 2022–2026 年鉴／截止日不变。证据见 `tools/research/watches-review-2026-12-27.json`。

2026-12-28 轮换重点品类 **香氛（fragrance）** 并复查 Prada Galleria 监控条目：
- 直接抓取美国官网 HTML 与 Product JSON-LD，复核两款静态可读香氛：**Byredo Havana Tonka Perfume Extract, 70 ml**（`0065207005`）仍为 **US$465（税前）**、`InStock`，两张官方原图 SHA-256 与本地文件逐字节一致；**Prada Paradoxe Eau de Parfum, 90 ml**（`1A1351_2HDZ_F0Z99_P_ML090`）仍为 **US$185（税前）**、`InStock`，两张官方渲染图 SHA-256 与本地文件逐字节一致。仅刷新这两款香氛的复核日期和依据；`Le Labo SANTAL 33` 与 `Byredo Bal d’Afrique` 保留 2026-12-26 复核日期。
- 其余香氛来源中，Dior J’adore、Gucci Bloom、Hermès Terre d’Hermès、MFK Baccarat Rouge 540（Baccarat 合作页面仍可静态读得 US$360、`InStock`，不推进 MFK 主来源日期）、Jo Malone London 返回 HTTP 403，Diptyque Tam Dao 返回 HTTP 429，内置浏览器在无头会话下不可用；未重试并保留原有报价与复核日期。**Prada Galleria Small Leather Bag — Black**（`1BA896_2CYS_F0002_V_YO0`）仍 301 重定向至 Prada 美国首页，目录页 `10102US` 仍列 `1BA896_NZV_F0002_V_EOO` 与 `1BA457_2CYS_F0002_V_YO0` 而未列 `1BA896_2CYS_F0002_V_YO0`，未作下架推断。香氛 Style Edit 现已满 10 款上限且无年鉴，2022–2026 年鉴／截止日、原图及其余商品保持不变。证据见 `tools/research/fragrance-review-2026-12-28.json`。

2026-12-30 轮换重点品类 **丝巾（scarves）** 并优先复查 Prada 监控条目及此前静态返回 HTTP 429 的品牌官方页：
- 在静态请求返回 HTTP 429 后，通过单标签页浏览器核实三件官方美国商品页及各自 CDN 原图 SHA-256：**Moynat Hôtel Moynat Silk Scarf 70**（`C30663-0001`／variant `59928339710297`）仍为 **US$400（税前）**、`InStock`、`ADD TO BAG` 可见；**Moynat Hôtel Moynat Hobo Bag — Brown**（`CI3625-0760`／variant `59928233115993`）仍为 **US$2,550（税前）**、`InStock`、`ADD TO BAG` 可见；**The Row Soft Margaux 15 — Black**（`W1255L133BLPL1SZ`／variant `40520094974057`）仍为 **US$4,700（税前）**、`OutOfStock`／`Sold Out`。三款官方首图与原记录 SHA-256 逐字节一致，仅刷新这三件商品的复核日期、价格依据及 The Row 售罄说明，并关闭所开标签页。
- **Prada Printed Silk Twill Scarf 55**（`1FF004_2DTP_F0V4C`）与 **Prada Galleria Small Leather Bag — Black**（`1BA896_2CYS_F0002_V_YO0`）本次静态请求均重定向至 Prada 美国首页（`https://www.prada.com/us/en.html`），且各自品类目录（`10085US`／`10062US`）未列对应 SKU；Dior、Hermès、Gucci 丝巾官网静态返回 HTTP 403，均未重试、未作下架推断并保留原有报价与复核日期。Diptyque Tam Dao 在同一浏览器页可见 `US $260` 与 `Add to bag`，因 JSON-LD `offers` 截断而保留 `2026-10-27` 原日期。其余商品、原图、44 份品牌图鉴与 2022–2026 年鉴／截止日均保持不变。证据见 `tools/research/scarves-review-2026-12-30.json`。

2026-12-31 轮换重点品类 **包袋（bags）** 并优先复查 Prada Galleria 重定向来源及其他监控条目：
- 直接抓取美国官网 HTML、JSON-LD 与内嵌商品状态，复核 4 款静态可读包袋（对应 5 条记录）：**Alaïa Le Teckel Medium Bag — Black**（`AA1S06033I061999U`）仍为 **US$3,050（税前）**、`InStock`；**Miu Miu Wander Matelassé Nappa Leather Hobo Bag — Black**（`5BC125_AN88_F0002_V_OOY`）仍为 **US$3,070（税前）**、`InStock`；**LOEWE Large Amazona 180 — Black**（`A039ASRX02-1100`，Style Edit 与 2026 包袋年鉴条目）仍为 **US$5,400（税前）**，750 像素官方原图与本地年鉴文件 SHA-256 逐字节一致（状态字段仍混合，不作库存承诺）；**Prada Bonnie Medium Leather Bag — Black**（`1BA426_2CYR_F0002_V_MOM`，2026 包袋年鉴）仍为 **US$3,700（税前）**、`InStock`，官方原图与本地文件 SHA-256 逐字节一致（历史 US$3,550 保留在 `priceHistory`）。仅刷新这 5 条记录的复核日期与依据；刚于 2026-12-30 核验的 Moynat Hobo 与 The Row Soft Margaux 15 保留 `2026-12-30` 日期。
- **Prada Galleria Small Leather Bag — Black**（`1BA896_2CYS_F0002_V_YO0`）两个美国站路径（`/us/en/p/small-prada-galleria-leather-bag/...` 与 `/us/en/p/prada-galleria-small-leather-bag/...`）均重定向至 Prada 美国首页，目录页 `10102US` 列 169 个 `1BA*` 标识仍不含该 SKU；但 Prada 全球目录页 `https://www.prada.com/ww/en/p/prada-galleria-small-leather-bag/1BA896_2CYS_F0002_V_YO0` 返回 HTTP 200（`JSON-LD` 含 `sku: 1BA896_2CYS_F0002_V_YO0`，无美元报价），证实该型号并未全球下架，保留 `2026-10-19` 复核日期与 US$5,100 原记录。Prada Scarf 55 仍重定向、LOEWE Lazy Crab 仍 404、Dior／Gucci／Bottega Veneta／Balenciaga／Louis Vuitton／CHANEL 官网返回 403、Fendi 超时，内置浏览器在无头会话下不可用（0 标签打开），均未重试并保留原有报价与日期。LOEWE Holiday 2026 Tim Burton 联名胶囊于 2026-11-12 发布，鉴于包袋 Style Edit 已满 12 款上限且 2026 年鉴保留 `2026-10-19` 截止日及 4 热门 + 2 限定胶囊结构，未替换既有选品。其余商品、原图、44 份品牌图鉴与 2022–2026 年鉴／截止日不变。证据见 `tools/research/bags-review-2026-12-31.json`。
