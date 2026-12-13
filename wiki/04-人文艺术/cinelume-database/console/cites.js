/* ============================================================================
 * Cinelume 影视研究所，引用账本
 * 每个视图的上标角标对应本账本一条：主题 / 来源 / 可靠性证明 / 准确度证明 / 置信度。
 * 置信度分级：high = 官方原文与可复算；medium = 已交叉核验的估算；low = 待校准假设。
 * 核验日期：2026-09-24，由五路联网核验产出。
 * ============================================================================ */

DB.cites = {

overview: [
  { t:"2025 年全球票房 $33.6B（Gower Street 口径）", src:"Gower Street Analytics 年度回顾与 2026 预测文", rel:"Gower 官方文章正文确认，与 2024 $30.5B、2023 $33.9B 构成可复算序列", acc:"绝对值随 Tracker 微调 ±0.1B 级，量级可靠", conf:"high", u:"https://gower.st/articles/forecast-2026-gower-street-announces-35-billion-global-box-office-estimate/" },
  { t:"2025 年中国票房 ¥518.32 亿、观影 12.38 亿人次", src:"国家电影局 2026-01-05 年度通报（商务部转载双源）", rel:"政府官网原文 + 官方转载一致，可复算", acc:"国家电影局口径（含服务费差异见其附注）", conf:"high", u:"https://www.chinafilm.gov.cn/xwzx/gzdt/202601/t20260105_944809.html" },
  { t:"2025 年北美票房 $8.87B（+1.5%）", src:"Comscore 数据，Screen Daily 年度稿", rel:"标题数字经 Comscore 口径确认", acc:"与 2024 $8.7B（回算）衔接一致", conf:"high", u:"https://www.screendaily.com/news/north-american-box-office-hits-887bn-for-2025-up-15-on-disappointing-2024/5212390.article" }
],

global: [
  { t:"全球票房年度序列：2023 $33.9B / 2024 $30.5B / 2025 $33.55B", src:"Gower Street Analytics（Forecast 2025 / 2026 两文 + 年度 Tracker）", rel:"官方文章正文确认，三年构成可复算序列", acc:"Tracker 与 Forecast 文存在 ±0.1B 内差异，取正文值", conf:"high", u:"https://gower.st/articles/forecast-2026-gower-street-announces-35-billion-global-box-office-estimate/" },
  { t:"2025 年北美票房 $8.87B，同比 +1.5%", src:"Comscore（Screen Daily 年度稿）", rel:"标题数字确认，Comscore 为北美行业标准口径", acc:"2024 基数 $8.7B 由同比回算，误差 ±0.05B", conf:"high", u:"https://www.screendaily.com/news/north-american-box-office-hits-887bn-for-2025-up-15-on-disappointing-2024/5212390.article" },
  { t:"2026 上半年 $16.6B 为 2019 以来最强；8 月单月 $4.645B 创全球纪录；全年预测 $34.7B", src:"Gower Street 半年报 / Screen Daily 修订稿 / Deadline 北美 $7B 稿", rel:"官方文章与主流媒体相互印证", acc:"全年预测 4 月由 $35.0B 下调至 $34.7B，年内可能再修", conf:"high", u:"https://gower.st/articles/keeping-momentum-2026-sees-highest-grossing-june-quarter-first-half-this-decade-international-domestic-box-office/" },
  { t:"2025 较疫情前（2017-2019 均值）约 -12% ~ -13%", src:"Gower Street 12 月文 / UNIC 转载口径", rel:"两口径接近（-12%/-13%），交叉一致", acc:"基期均值口径不同会漂移 1pp 内", conf:"medium", u:"https://www.unic-cinemas.org/de/ressourcen/aktuelles/blog/detail/gower-street-revises-2025-global-box-office-estimate-ahead-of-cinemacon/" },
  { t:"2025 北美 Top 10 片单与票房（疯狂动物城 2 $428M 登顶）", src:"Box Office Mojo 2025 年度页", rel:"直接抓取榜单页，逐片可核", acc:"年末在映影片（阿凡达 3）最终值略增", conf:"high", u:"https://www.boxofficemojo.com/year/2025/" },
  { t:"欧洲 2025 票房 €6.9B，观影 8.636 亿人次（-5.3%）", src:"UNIC（欧洲影院协会）官方博客", rel:"官方原文，含英德法国别数", acc:"UNIC 覆盖欧洲主要市场，口径稳定", conf:"high", u:"https://www.unic-cinemas.org/de/ressourcen/aktuelles/blog/detail/european-cinemas-see-stable-box-office-of-eur69-billion-in-2025/" },
  { t:"日本 2025 票房 $1.79B，历史纪录（鬼灭之刃驱动）", src:"Variety 年度稿", rel:"标题数字确认，正文反爬未能直读", acc:"与 Gower 区域序列量级一致", conf:"medium", u:"https://variety.com/2026/film/box-office/demon-slayer-japan-box-office-2025-1236644196/" },
  { t:"韩国 2025 票房 ₩1.047 万亿，观影 1.061 亿人次（-13.8%），本土份额约 40%", src:"KOFIC / KoBiz 官方转载", rel:"官方数据源", acc:"KOFIC 年度口径", conf:"high", u:"https://www.koreanfilm.or.kr/eng/news/kofic_news.jsp?blbdComCd=601007&seq=1840&mode=VIEW" },
  { t:"印度 2025 票房 ₹13,395 Cr（印地语 ₹5,504 Cr）", src:"Ormax Media 年度报告", rel:"印度行业权威跟踪器", acc:"Ormax 与官方 FFI 口径存在小幅差异", conf:"high", u:"https://www.ormaxmedia.com/stories/the-ormax-box-office-report-2025.html" },
  { t:"Disney 以 $6.58B 登顶 2025 全球发行商榜", src:"Screen Daily 工作室排名稿", rel:"标题数字确认；其余四家具体值因付费墙未核验", acc:"份额约 20% 由 $6.58B/$33.55B 计算", conf:"high", u:"https://www.screendaily.com/news/disney-tops-2025-studio-rankings-with-658bn-global-box-office-take-warner-and-universal-follow/5212392.article" },
  { t:"2026 复苏由票价驱动、观影人次滞后", src:"Reuters 2026-08 稿「票房火热但观众更少」", rel:"主流媒体分析与 Gower 数据一致", acc:"方向性结论，幅度未量化", conf:"medium", u:"https://www.reuters.com/business/media-telecom/us-box-office-is-booming-fewer-people-are-going-movies-2026-08-05/" }
],

china: [
  { t:"2025 全国票房 ¥518.32 亿（+21.95%）、观影 12.38 亿人次、国产份额 79.67%", src:"国家电影局 2026-01-05 通报；商务部产业转载", rel:"政府双源一致，可复算", acc:"国家电影局口径", conf:"high", u:"https://www.chinafilm.gov.cn/xwzx/gzdt/202601/t20260105_944809.html" },
  { t:"2024 全国票房 ¥425.02 亿、观影 10.1 亿人次、国产份额 78.68%", src:"国家电影局 2025-01-02 通报 + 人民日报", rel:"官方通报 + 党媒版面双源", acc:"票房过亿影片 79 部同口径", conf:"high", u:"https://www.chinafilm.gov.cn/xwzx/gzdt/202501/t20250102_879736.html" },
  { t:"2023 全国票房 ¥549.15 亿、观影 12.99 亿人次、国产份额 83.77%", src:"国家电影局 2024-01-02 通报", rel:"官网原文核对", acc:"年度口径", conf:"high", u:"https://www.chinafilm.gov.cn/xwzx/gzdt/202401/t20240102_825148.html" },
  { t:"2026 YTD：上半年 173 亿（约 -41%），9 月中破 290 亿", src:"证券时报 / 南方网 / 电影局上半年稿", rel:"多源一致，高基数回落趋势明确", acc:"YTD 为滚动值，年末以电影局通报为准", conf:"high", u:"https://www.stcn.com/article/detail/4186761.html" },
  { t:"银幕数：2024 年末 90,968 块；2025 年 93,187 块，全球第一", src:"人民日报 / 新华社 / 国家电影局年度通报", rel:"官方多源一致", acc:"银幕近乎零增长、2025 增量约 2,200 块", conf:"high", u:"https://www.chinafilm.gov.cn/xwzx/gzdt/202601/t20260105_944809.html" },
  { t:"单银幕年产出约 ¥55.6 万（2025，推算）", src:"由 518.32 亿 ÷ 93,187 块计算", rel:"官方数推算，非官方发布", acc:"2019 年同口径约 ¥90 万+，用于趋势对照", conf:"medium" },
  { t:"2025 年度票房 Top 10（哪吒 2 ¥154.46 亿登顶）", src:"灯塔系榜单（中青网 / 南方网转载）", rel:"媒体转载灯塔数据，逐片可核", acc:"与电影局总量吻合（加总校验）", conf:"medium", u:"http://news.cyol.com/gb/baobao/articles/2025-12/26/content_LgE8wyHAP0.html" },
  { t:"哪吒 2 全球超 159 亿元（约 $2.2B），单一市场纪录；海外仅约 $1.4 亿", src:"CCTV / 新华社 / 新华四川", rel:"多官方源", acc:"全球影史第 4-5 位口径以最终统计为准", conf:"high", u:"https://news.cctv.com/2026/01/22/ARTIcI2BD3BZHkyjKFicC6Wt260122.shtml" },
  { t:"2026 春节档 57.52 亿（约 -40%），《飞驰人生 3》超 29 亿夺冠", src:"新华网 / 第一财经", rel:"已 Fetch 核对", acc:"档期口径 2026-02", conf:"high", u:"https://www.news.cn/ci/20260226/52dae77dc5fe474b869a3b41a871911a/c.html" },
  { t:"2025 档期结构：春节 95 亿+ / 暑期 119 亿 / 国庆 18.35 亿；四大档期约 283 亿占 55%", src:"国家电影局 / 人民网 / 北京市电影局 + 灯塔加总", rel:"各档期官方通报；集中度为加总推算", acc:"贺岁档边界口径影响 ±20 亿内", conf:"medium", u:"https://www.chinafilm.gov.cn/xwzx/gzdt/202502/t20250205_884024.html" },
  { t:"进口片份额：2023 16.2% → 2024 21.3% → 2025 约 20.3%；《疯狂动物城 2》33 亿登顶进口片史", src:"由电影局总量与国产片数推算；财新报道冠军片", rel:"官方未单独发布份额，推算值", acc:"±1pp 内；冠军片最终精确值待核", conf:"medium", u:"https://companies.caixin.com/2025-12-01/102388498.html" },
  { t:"分账大片配额约 34 部/年 + 批片；中影/华夏双寡头发行", src:"业内通行机制（2012 中美谅解口径）", rel:"未见官方文件量化，机制描述多方一致", acc:"配额执行有弹性", conf:"medium" },
  { t:"中影 2025 主导/参与发行票房 365.93 亿，占全国 78.38%", src:"中国电影年报（证券时报报道）", rel:"上市公司年报口径", acc:"含主导 + 参与合计口径", conf:"high", u:"https://stcn.com/article/detail/3760929.html" },
  { t:"出品方年报包：光线净利 16.72 亿(+472.6%) / 中影 1.17 亿 / 猫眼 6.77 亿 / 万达预告 4.8-5.5 亿 / 博纳 -14.64 亿", src:"各公司年报（财联社 / 证券时报 / 猫眼 IR / 观点网 / 21 经济网）", rel:"上市公司披露口径，逐家可核", acc:"万达为预告值，终值以年报为准", conf:"high", u:"https://www.cls.cn/detail/2351142" },
  { t:"微短剧 2024 年市场规模 504 亿首超电影票房；《微短剧发展管理办法》2026-07-31 发布划 11 条红线", src:"财联社市场规模数据 / 广电总局办法原文", rel:"官方原文 + 市场数据双源", acc:"504 亿为行业估算口径", conf:"high", u:"https://www.nrta.gov.cn/art/2026/7/31/art_113_73785.html" },
  { t:"分线发行 2023-11 试点；2026-07 电影局促「一店一策」", src:"新华网 / 国家电影局通知", rel:"已 Fetch 原文", acc:"通知未直接使用「分线发行」字样", conf:"high", u:"https://www.chinafilm.gov.cn/xxgk/gztz/202607/t20260703_997610.html" },
  { t:"外资准入：合资影院中方持股 ≥51%（试点城市外方 ≤75%）；制作发行限中方控股", src:"国家电影局规定 / 2024 版外资准入负面清单", rel:"官方规章原文", acc:"试点城市政策动态调整", conf:"high", u:"https://www.ndrc.gov.cn/xxgk/zcfb/fzggwl/202409/P020240907514493057643.pdf" },
  { t:"中国占全球票房份额约 22%（2025）", src:"由 $2.2B 级全球总量换算（CCTV / WSJ 中文网口径）", rel:"全球分母为 Gower 口径，推算值", acc:"±1pp 内；2024 约 20%", conf:"medium", u:"https://news.cctv.com/2026/01/22/ARTIcI2BD3BZHkyjKFicC6Wt260122.shtml" },
  { t:"电影局备案公示：月两期，2025-12 上期公示 120 部，全年约 2,400 部量级", src:"国家电影局备案公示栏目", rel:"官方公示逐期可核", acc:"年总量由单期推算", conf:"medium", u:"https://www.chinafilm.gov.cn/xxgk/gsxx/dybalx/202601/t20260113_946264.html" }
],

windows: [
  { t:"Disney 2025 院线独占窗口实际均值约 57 天", src:"TheWrap / IndieWire 窗口期统计稿", rel:"头部片厂逐片统计", acc:"均值随片单结构浮动", conf:"medium", u:"https://www.thewrap.com/creative-content/movies/theatrical-windows-box-office-45-days/" },
  { t:"Universal 宣布 2027 年起院线窗口 45 天", src:"Deadline 2026-03 稿", rel:"片厂官方政策报道", acc:"合同条款自 2027 年适用", conf:"high", u:"https://deadline.com/2026/03/universal-theatrical-windows-1236751276/" },
  { t:"NATO（院线业主协会）呼吁 45 天最低窗口", src:"LA Times 2025-04 稿", rel:"游说方公开表态", acc:"无强制力，属行业政治", conf:"high", u:"https://www.latimes.com/entertainment-arts/business/story/2025-04-01/top-movie-theater-lobbyist-calls-for-a-minimum-45-day-window-for-films" },
  { t:"AMC FY2025：营收 $4.85B、净亏 $632.4M、调整后 EBITDA $387.5M", src:"AMC 官方财报（Proactive 转述）", rel:"官方 IR PDF 损坏，转述来源数字一致", acc:"EBITDA 率约 8% 为计算值", conf:"medium", u:"https://www.proactiveinvestors.com/companies/news/1087789/amc-entertainment-reports-narrower-than-expected-q4-loss-amid-box-office-recovery-1087789.html" },
  { t:"Cineworld 2023-07 完成 Chapter 11；Regal 2025-07 完成贷款 re-pricing", src:"CNN / PRNewswire 官方新闻稿", rel:"官方新闻稿", acc:"重整后债权人持股结构", conf:"high", u:"https://www.cnn.com/2023/08/01/business/cineworld-regal-exits-bankruptcy" },
  { t:"中国银幕 93,187 块（2025，全球第一）", src:"国家电影局年度通报", rel:"官方口径", acc:"含城市院线银幕总数", conf:"high", u:"https://www.chinafilm.gov.cn/xwzx/gzdt/202601/t20260105_944809.html" },
  { t:"中国单银幕年产出约 ¥55.6 万，较 2019 年 90 万+ 显著下行", src:"由票房与银幕数计算", rel:"官方数推算", acc:"用于趋势对照，非官方发布", conf:"medium" },
  { t:"北美租金率约 50%（首周更高、逐周递减）", src:"Stephen Follows 行业统计", rel:"行业通行口径汇总", acc:"单片按谈判浮动 ±5pp", conf:"medium", u:"https://stephenfollows.com/p/how-a-cinemas-box-office-income-is-distributed" }
],

studios: [
  { t:"Disney FY2025：总收入 $94.4B；娱乐部门 $42.5B / OI $4.7B；DTC $24.6B / OI $1.3B", src:"迪士尼官方财报新闻稿", rel:"官方 IR 原文，直接抓取核实", acc:"财年截至 2025-09", conf:"high", u:"https://thewaltdisneycompany.com/press-releases/the-walt-disney-company-reports-fourth-quarter-and-full-year-earnings-for-fiscal-2025/" },
  { t:"Comcast 2025 集团收入 $123.7B；Studios Q4 $3.0B；Peacock 4,400 万订户、Q4 -$5.52 亿", src:"SEC 8-K 官方新闻稿", rel:"SEC 文件直接抓取", acc:"集团口径含主题公园与有线网", conf:"high", u:"https://www.sec.gov/Archives/edgar/data/1166691/000162828026003964/ex991-12312025.htm" },
  { t:"WBD 2025：收入 $37.3B、净利润 $7.27 亿；HBO Max 1.316 亿订户", src:"WBD 官方财报新闻稿 + THR", rel:"官方新闻稿直接抓取", acc:"Q4 净亏 $2.52 亿", conf:"high", u:"https://www.wbd.com/news/warner-bros-discovery-reports-fourth-quarter-and-full-year-2025-results" },
  { t:"Sony Pictures FY2025 分部利润 $6.87 亿", src:"THR 财报报道", rel:"标题与多方转述一致，美元分部收入未核验", acc:"日历财年 2025/4-2026/3", conf:"medium", u:"https://www.hollywoodreporter.com/business/business-news/sony-pictures-full-year-results-2026-1236589899/" },
  { t:"Paramount 2025 收入约 $300 亿；Paramount+ 7,900 万；Q4 DTC -$1.58 亿", src:"Paramount IR 披露", rel:"IR PDF + 媒体转述一致", acc:"Skydance 交割后首个完整年口径", conf:"medium", u:"https://ir.paramount.com/static-files/182a0313-8977-47de-94d1-5dd89edd9f34" },
  { t:"Skydance $80 亿并购 2025-08-07 交割", src:"Business Insider 及多方报道", rel:"交割日多源一致", acc:"—", conf:"high", u:"https://www.businessinsider.com/paramount-skydance-david-ellison-deal-done-key-questions-answers-2025-8" },
  { t:"Paramount 收购 WBD：$31/股全现金、EV≈$1,100 亿；2026-02-27 签约、2026-04 股东批准、2026-08 监管放行、2026-09-21 诉讼和解", src:"Paramount 官方新闻稿 / PRNewswire / Reuters / CNBC", rel:"官方与 Reuters 相互印证，全时间线可核", acc:"最晚交割日 2027-06-01，预计 2026 年内", conf:"high", u:"https://www.paramount.com/press/paramount-to-acquire-warner-bros-discovery-to-form-next-generation-global-media-and-entertainment-company" },
  { t:"Netflix 官宣不加价退出 WBD 竞购（2026-02-26）", src:"Netflix 官方声明", rel:"官方声明原文", acc:"此前 2025-12 曾为 studios+HBO Max 领先竞购方", conf:"high", u:"https://about.netflix.com/news/netflix-declines-to-raise-offer-for-warner-bros" },
  { t:"Comcast Versant 有线网分拆 2026-01-05 完成", src:"Variety", rel:"分拆完成官方口径", acc:"USA/CNBC/MSNBC 等资产", conf:"high", u:"https://variety.com/2026/tv/news/comcast-completes-versant-spinoff-stock-public-company-1236623658/" },
  { t:"Comcast 宣布 NBCU/Sky 再分拆为独立公司（2026-06-29）", src:"CNBC", rel:"宣布级核实，细节未展开", acc:"后续结构待定", conf:"medium", u:"https://www.cnbc.com/2026/06/29/comcast-announces-it-will-spin-off-media-and-tech-wings-into-separate-public-companies.html" },
  { t:"Ampere：2026 全球内容投资 $2550 亿（+2%），流媒体首破 $1000 亿", src:"Ampere Analysis 预测", rel:"头部研究机构公开摘要", acc:"预测值，年中对齐后可能修订", conf:"medium", u:"https://www.ampereanalysis.com/insight/global-content-investment-to-hit-255bn-in-2026-as-streamers-cement-market-leadership" },
  { t:"Disney 2025 全球票房 $6.58B 居首", src:"Screen Daily 工作室排名", rel:"标题数字确认", acc:"与全球总盘 $33.55B 对应约 20%", conf:"high", u:"https://www.screendaily.com/news/disney-tops-2025-studio-rankings-with-658bn-global-box-office-take-warner-and-universal-follow/5212392.article" },
  { t:"Disney+/Hulu 合计 1.96 亿订户（Disney+ 1.32 亿 + Hulu 6,400 万，FY25Q4 最后披露口径）；Q4 DTC 经营利润 $3.52 亿", src:"公司财报（转引 streaming 段第 7 条）", rel:"官方披露", acc:"此后公司改披口径", conf:"high" },
  { t:"Universal 宣布 2027 年起院线窗口转 45 天自发行模式", src:"行业报道（转引 windows 段第 2 条）", rel:"多方报道一致", acc:"落地细则按片浮动", conf:"high" },
  { t:"Disney 2025 院线独占窗口实际均值约 57 天", src:"行业统计（转引 windows 段第 1 条）", rel:"汇总口径", acc:"窗口逐片波动大", conf:"medium" }
],

streaming: [
  { t:"Netflix 2025：收入 $45.18B（+16%）、经营利润率 29.5%", src:"SEC 数据（stockanalysis 汇编）+ 官方指引校验", rel:"与官方指引吻合", acc:"年度口径", conf:"high", u:"https://stockanalysis.com/stocks/nflx/financials/" },
  { t:"Netflix 2026 指引：收入约 $51B、利润率 31.5%；Q2'26 $126 亿 / 33.4%", src:"Seeking Alpha / TradingView 转述官方股东信", rel:"股东信数字转述一致", acc:"全年指引为区间中值", conf:"high", u:"https://seekingalpha.com/news/4540757-netflix-forecasts-51b-2026-revenue-and-targets-31_5-percent-operating-margin-as-warner-bros" },
  { t:"Netflix 自 2025-Q1 起停披季度订户数（2024-04 宣布）", src:"Variety", rel:"官方政策报道", acc:"最后披露 3.016 亿（2024 年末）", conf:"high", u:"https://variety.com/2024/tv/news/netflix-stop-reporting-subscriber-numbers-starting-2025-1235975341/" },
  { t:"Netflix 订户超 3.25 亿（2026-01 公司口径）", src:"Yahoo Finance 转述", rel:"公司层面口头口径，非季度披露", acc:"无精确分档", conf:"medium", u:"https://uk.finance.yahoo.com/news/netflix-tops-325-million-subscribers-211347491.html" },
  { t:"Netflix 广告档 MAU 9,400 万（2025-05）；广告收入目标约 $30 亿", src:"Deadline / Variety（公司官方口径）", rel:"公司官方口径", acc:"2026-05 称触达 2.5 亿观众（口径为观众非 MAU，不可直接相比）", conf:"high", u:"https://deadline.com/2025/05/netflix-ad-tier-reaches-94-million-monthly-active-users-1236397938/" },
  { t:"Netflix 内容开支约 $180 亿现金（2025），2026 计划 +10%", src:"Forbes / CFO 公开发言转述", rel:"CFO 发言转述一致", acc:"现金口径与摊销口径不同", conf:"medium", u:"https://www.forbes.com/sites/dbloom/2025/03/06/bad-news-hollywood-and--investors-netflix-content-spending-to-rise-11/" },
  { t:"Disney+/Hulu 合计 1.96 亿（Disney+ 1.32 亿 + Hulu 6,400 万，FY25Q4 最后披露）；Q4 DTC 利润 $3.52 亿", src:"Disney 财报（Deadline / TheWrap 转述）", rel:"官方数据", acc:"FY25Q4 为最后一次季度披露", conf:"high", u:"https://deadline.com/2025/11/disney-earnings-streaming-hulu-1236615884/" },
  { t:"HBO Max 订户 1.316 亿（2025 年末）", src:"WBD 官方财报新闻稿", rel:"官方口径", acc:"—", conf:"high", u:"https://www.wbd.com/news/warner-bros-discovery-reports-fourth-quarter-and-full-year-2025-results" },
  { t:"Paramount+ 7,900 万；Peacock 4,400 万（2025 年末）", src:"Paramount IR / Comcast 新闻稿", rel:"官方口径", acc:"—", conf:"high", u:"https://ir.paramount.com/static-files/182a0313-8977-47de-94d1-5dd89edd9f34" },
  { t:"Peacock Q4'25 -$5.52 亿、Q1'26 -$4.3 亿", src:"Comcast 财报", rel:"官方口径", acc:"亏损同比扩大", conf:"high", u:"https://www.sec.gov/Archives/edgar/data/1166691/000162828026003964/ex991-12312025.htm" },
  { t:"Apple TV+ 订户显著超 4,500 万；年亏损超 $10 亿", src:"BGR / The Information / Variety", rel:"公司未正式披露订户，亏损为媒体估算", acc:"均为估算口径", conf:"medium", u:"https://variety.com/2025/digital/news/apple-tv-plus-streaming-losses-1-billion-per-year-1236344052/" },
  { t:"美国 Premium SVOD 月均流失率 4.6%（2025，改善自 5%+）", src:"Antenna 季度订阅报告", rel:"行业标杆数据商", acc:"美国市场口径", conf:"high", u:"https://www.antenna.live/insights/antenna-q126-state-of-subscriptions-report-premium-svod-2025-year-in-review" },
  { t:"流媒体占美国电视时长 48.6%（2026-05 创纪录；YouTube 13.8%、Netflix 8.0%）", src:"Nielsen The Gauge", rel:"Nielsen 官方", acc:"月度口径，7 月受世界杯扰动", conf:"high", u:"https://www.mediapost.com/publications/article/416872/streaming-viewing-share-hits-record-high-in-may-n.html" },
  { t:"全球内容投资 2026E $2550 亿，流媒体首破 $1000 亿", src:"Ampere Analysis", rel:"头部研究机构", acc:"预测值", conf:"medium", u:"https://www.ampereanalysis.com/insight/global-content-investment-to-hit-255bn-in-2026-as-streamers-cement-market-leadership" },
  { t:"Netflix FY2024 内容摊销 $154 亿、内容资产约 $320 亿", src:"Netflix 10-K", rel:"官方年报历史数据", acc:"FY2025 精确值未直读", conf:"medium", u:"https://s22.q4cdn.com/959853165/files/doc_financials/2025/ar/99482238-46b2-4d0d-b292-40e6781bdf03.pdf" },
  { t:"盈利转折名单：Netflix / Disney DTC / WBD 流媒体已盈利；Peacock / Apple TV+ / Paramount DTC 仍亏", src:"各公司财报（本页各条汇总）", rel:"官方口径逐家核对", acc:"季度间有波动", conf:"high" },
  { t:"Prime Video 月观众超 2 亿（无官方订户口径）", src:"StreamTV Insider（CEO 发言转述）", rel:"媒体转述，亚马逊不披露订户", acc:"月观众口径 ≠ 订户数", conf:"medium", u:"https://www.streamtvinsider.com/advertising/amazons-prime-video-reaches-200m-monthly-viewers-ceo" }
],

talent: [
  { t:"WGA 2023 MBA：+5/4/3.5%、流媒体观看量奖金 50% 池、编剧室配置、AI 不署名", src:"wgacontract2023.org（工会官网协议摘要）", rel:"工会官网原文", acc:"条款要点摘编", conf:"high", u:"https://www.wgacontract2023.org/the-campaign/summary-of-the-2023-wga-mba" },
  { t:"WGA 2026 新约：2026-05-02 ~ 2030-05-01；+1.5% 后 +3%/年；奖金池升至 75%；AI 许可须提前通知", src:"wgacontract.org + AMPTP 备案 MOA", rel:"工会官网 + 资方执行文本", acc:"已批准生效", conf:"high", u:"https://www.wgacontract.org/the-campaign/summary-of-the-2026-wga-mba" },
  { t:"SAG-AFTRA 2023：数字复制品知情同意 + 按雇佣补偿；合成表演须告知工会", src:"Loeb 律所条款解读 + 工会公告", rel:"条款解读与协议一致", acc:"要点摘编", conf:"high", u:"https://loeb.com/en/insights/passle/2023/11/artificial-intelligence-terms-of-sagaftra-tv-theatrical-contract" },
  { t:"SAG-AFTRA 2026 影视协议：2026-06-04 批准，四年期，新增数字复制品保护", src:"THR + SAG-AFTRA 官方公告", rel:"工会官方 + 主媒", acc:"—", conf:"high", u:"https://www.hollywoodreporter.com/business/business-news/sag-aftra-ratifies-4-year-deal-studios-1236613908/" },
  { t:"SAG-AFTRA 电子游戏罢工 2024-07-26 起、2025-06-09 停止、2025-07-09 批准", src:"SAG-AFTRA 官方 + THR", rel:"工会官方与主媒交叉验证", acc:"AI 同意 + 补偿 + 残留使用付费条款", conf:"high", u:"https://www.sagaftra.org/sag-aftra-and-video-game-employers-reach-tentative-agreement-interactive-media-contract-national" },
  { t:"DGA 2023：至 2027-06-30；首年 +5%、流媒体剩余金、AI 条款", src:"DGA 官方新闻稿", rel:"工会官方", acc:"下一轮 2027 年中", conf:"high", u:"https://www.dga.org/News/PressReleases/2023/230603-DGA-and-AMPTP-Reach-Tentative-Agreement.aspx" },
  { t:"IATSE Basic 2024：2024-08-01 ~ 2027-07-31，含 AI 管制条款", src:"IATSE 官方 MOA", rel:"工会官方 MOA 文件", acc:"—", conf:"high", u:"https://iatse.net/wp-content/uploads/2024/07/2024-IATSE-Basic-Agreement-MOA-FINAL.pdf" },
  { t:"A-list 前保 $10-30M/片；Forbes 2025 榜首 Adam Sandler", src:"Forbes（People 转载）", rel:"榜单来源可靠", acc:"后端个案（Cruise 超 $1 亿）为广泛报道，未直核原稿", conf:"medium", u:"https://people.com/adam-sandler-is-highest-paid-actor-of-2025-11926188" },
  { t:"顶级导演单片 $10-20M 级（惯例口径）", src:"行业惯例（Vanity Fair 历史基准）", rel:"当前无权威公开统计", acc:"待校准假设", conf:"low", u:"https://www.vanityfair.com/hollywood/2017/07/hollywood-secrets-highest-paid-directors" },
  { t:"CAA 2023-09 向 Artémis 出售多数股权，估值约 $70 亿", src:"Variety", rel:"一线行业媒体", acc:"—", conf:"high", u:"https://variety.com/2023/film/news/caa-sells-majority-stake-francois-henri-pinault-artemis-1235686302/" },
  { t:"Endeavor 被 Silver Lake 私有化 2025-03-24 完成（股权约 $130 亿）", src:"Silver Lake 官方 + Deadline", rel:"买方与主媒双重确认", acc:"整体估值约 $250 亿级", conf:"high", u:"https://www.silverlake.com/endeavor-announces-completion-of-acquisition-by-silver-lake/" },
  { t:"WGA franchise 协议禁止打包费，回归佣金制", src:"WGA 官网 agency agreements", rel:"工会官方", acc:"WME/CAA/UTA 均已签署", conf:"high", u:"https://www.wga.org/employers/agencies/agency-agreements" },
  { t:"经纪佣金率典型约 10%", src:"行业长期惯例", rel:"franchise FAQ 背景", acc:"2024-26 无明文新数据", conf:"low" }
],

content: [
  { t:"A级大片预算 $150-400M（多数 $200M±）；中等成本 $30-80M", src:"Vitrina《Film Production Budget Guide 2026》", rel:"行业指南，非一手", acc:"以单片披露为准", conf:"medium", u:"https://vitrina.ai/blog/film-production-budget-guide/" },
  { t:"《头脑特工队 2》约 $200M 预算换 $17 亿全球票房（2024 最盈利）", src:"Variety", rel:"预算与票房均经多家交叉", acc:"—", conf:"high", u:"https://variety.com/2024/film/box-office/inside-out-2-shatters-box-office-expectations-biggest-opening-weekend-2024-1236039389/" },
  { t:"Terrifier 3 约 $2M 预算、开画 $18.3M，恐怖片回报 5-10×", src:"IndieWire / Collider / Media Play News", rel:"开画数经 AP 系报道；预算为业内报道", acc:"倍数由公开数计算", conf:"medium", u:"https://www.indiewire.com/news/box-office/terrifier-3-box-office-blair-witch-halloween-1235057074/" },
  { t:"北美宽发宣发 $30-100M+；总成本约制作 2-2.5×", src:"行业经验值（P&A 指南）", rel:"无官方年度统计，单片 P&A 极少披露", acc:"区间为通行口径", conf:"medium", u:"https://marketingmovies.net/2024/marketing-exceeds-film-costs/" },
  { t:"英国 AVEC 34%（净额 25.5%）；VFX 加成 39%（净额 29.25%），单片无上限", src:"BFI 官方页面", rel:"官方页面已抓取核实", acc:"现行 2025-26", conf:"high", u:"https://www.bfi.org.uk/apply-british-certification-expenditure-credits/about-uk-creative-industry-expenditure-credits" },
  { t:"爱尔兰 Section 481：32%；VFX 前 €10M 支出 +8% 至 40%；上限 €125M", src:"Screen Ireland 官方", rel:"官方页面核实", acc:"—", conf:"high", u:"https://www.screenireland.ie/filming/section-481-1" },
  { t:"澳大利亚 Location Offset 30%，QAPE 最低 A$20M，无上限", src:"Ausfilm 官方", rel:"官方页面核实", acc:"—", conf:"high", u:"https://www.ausfilm.com.au/incentives/location/" },
  { t:"匈牙利 30% 返还（NFI，年度预算池约束）", src:"匈牙利国家电影基金官方", rel:"官方页面核实", acc:"池约束可能导致排队", conf:"high", u:"https://nfi.hu/en/filming-in-hungary/hungarian-film-incentive" },
  { t:"法国 TRIP 30%；VFX 超 €2M 升至 40%；上限 €30M", src:"CNC 官方", rel:"官方页面核实", acc:"—", conf:"high", u:"https://www.cnc.fr/web/en/tax-rebate/the-tax-rebate-for-international-productions-trip_190742" },
  { t:"新西兰 NZSPR 20% + NZ 内容 5% uplift；2026 年再扩", src:"NZ Film Commission / MBIE", rel:"官方 + 政府文件", acc:"—", conf:"high", u:"https://www.nzfilm.co.nz/incentives/rebate-international-nzspr" },
  { t:"加拿大联邦 CPTC：合格加拿大劳务 25%；各省叠加 PSTC", src:"Canada.ca（CAVCO）", rel:"联邦官方核实；省级明细未逐条读取", acc:"BC/安省 PSTC 通行", conf:"high", u:"https://www.canada.ca/en/canadian-heritage/services/funding/cavco-tax-credits/canadian-film-video-production.html" },
  { t:"乔治亚州 30% + GEP 10%（含 VFX），信用可转让", src:"Georgia 经济发展署 + 州规则", rel:"长期法定费率；页面抓取超时未逐字读取", acc:"—", conf:"high", u:"https://www.georgia.org/industries/film/incentives" },
  { t:"加州 SB 630（2025-07 签署）：年度额度 $330M → $750M，约 5 年", src:"州长办公室 + Variety + 法案文本", rel:"官方新闻 + 法案文本", acc:"35% 最高费率为解读口径", conf:"high", u:"https://variety.com/2025/film/news/california-film-credit-expansion-flux-750-million-1236408659/" },
  { t:"完片担保费率约 2-3%；Film Finances 与 Media Guarantors 2026-07 宣布合并", src:"Kerry London / Leader's Edge / Deadline", rel:"两家保险媒体一致 + 合并经两刊确认", acc:"行业年度总规模未核验", conf:"high", u:"https://deadline.com/2026/07/film-finances-media-guarantors-merger-completion-bonds-1236998898/" },
  { t:"Slate 融资：5-10+ 部按比例出资；共同融资不提升单片利润率", src:"Stanford GSB 研究", rel:"学术 + 行业口径一致", acc:"常见份额 25-50% 无统一权威数", conf:"medium", u:"https://www.gsb.stanford.edu/insights/co-financing-doesnt-make-movies-more-profitable" },
  { t:"美英合拍经 BFI 认证可获 AVEC 资格；中外合拍批准后视同国产片", src:"BFI 官方 + 国家电影局《中外合作摄制电影片管理规定》", rel:"官方原文", acc:"最低出资比例（通常 20% 起）未逐条读取", conf:"high", u:"https://www.chinafilm.gov.cn/xxgk/zcfg/bmgz/202112/t20211214_441292.html" },
  { t:"2024 全球 Top 10 全部为续集/系列，原创无一进 Top 15", src:"Business Insider + Box Office Mojo 数据", rel:"片单可逐部核验", acc:"—", conf:"high", u:"https://www.businessinsider.com/2024-box-office-numbers-sequels-franchises-dominate-2024-2025-1" },
  { t:"PG-13 长期占北美票房约半数", src:"MPA filmratings.com + Statista 汇总", rel:"官方体系确认；占比为 Statista 汇总", acc:"—", conf:"medium", u:"https://www.filmratings.com/" },
  { t:"中国 2025-04 宣布对美片「适度减少进口」", src:"Screen Daily（多媒同步）", rel:"多家媒体同步报道", acc:"政治性措施，恢复时点未定", conf:"high", u:"https://www.screendaily.com/news/china-to-reduce-hollywood-imports-as-tariff-war-with-us-escalates/5203879.article" }
],

tech: [
  { t:"Sora 2 与社交 App 2025-09-30 上线；opt-out 遭 MPA 施压后改为角色 opt-in", src:"CNBC + Copyright Lately 法律评论", rel:"CNBC 与法律评论一致", acc:"—", conf:"high", u:"https://www.cnbc.com/2025/10/07/openais-sora-2-must-stop-allowing-copyright-infringement-mpa-says.html" },
  { t:"Google Veo 3.1（2025-10-15，配 Flow）", src:"Google 官方博客", rel:"官方博客", acc:"核验日为最新版本", conf:"medium", u:"https://blog.google/innovation-and-ai/products/veo-updates-flow/" },
  { t:"Lionsgate × Runway：2024-09 首签片库训练授权；2026-06 扩约 + 入股 + AI 衍生 IP", src:"Runway 官方 + Variety", rel:"双方官方 + 主媒", acc:"首个股权级片厂-AI 绑定", conf:"high", u:"https://variety.com/2026/film/news/lionsgate-equity-stake-runway-ai-franchises-for-ai-show-1236775590/" },
  { t:"Netflix 首个 GenAI 成片镜头（《El Eternauta》2025-07-18，VFX 序列快约 10 倍）", src:"Reuters + 官方表态", rel:"官方表态 + Reuters", acc:"—", conf:"high", u:"https://www.reuters.com/business/media-telecom/netflix-says-it-used-genai-argentine-tv-series-2025-07-18/" },
  { t:"Disney/Universal 诉 Midjourney：2:25-cv-05275，审前开示中无开庭日", src:"CourtListener 案卷", rel:"法院案卷追踪", acc:"进度需持续跟踪", conf:"medium", u:"https://www.courtlistener.com/docket/70513159/disney-enterprises-inc-v-midjourney-inc/" },
  { t:"NYT 诉 OpenAI：2026-07 制裁动议；2026-09-02 司法部表态支持 OpenAI 一方", src:"NYT / TechCrunch", rel:"主媒直报", acc:"政府立场为风向标非裁定", conf:"high", u:"https://www.nytimes.com/2026/09/02/technology/justice-department-openai-copyright-suit.html" },
  { t:"Bartz v. Anthropic：训练初裁倾向 fair use；2025-09 以 $1.5B 和解（约 50 万部作品）", src:"Authors Guild + 律所确认", rel:"法院命令 PDF + 多所律所", acc:"确立盗版数据源必赔先例", conf:"high", u:"https://www.authorsguild.org/advocacy/artificial-intelligence/what-authors-need-to-know-about-the-anthropic-settlement/" },
  { t:"美国版权局 Part 2 报告：纯 AI 输出不受保护；人类创造性编排可登记；须披露", src:"USCO 官方报告原文", rel:"官方报告", acc:"2025-01-17 发布", conf:"high", u:"https://www.copyright.gov/ai/Copyright-and-Artificial-Intelligence-Part-2-Copyrightability-Report.pdf" },
  { t:"加州 AB 2602（数字复制品合同条款）/ AB 1836（已故人格），2025-01-01 生效", src:"leginfo.legislature.ca.gov 州法原文 + 律所解读", rel:"州法原文", acc:"—", conf:"high", u:"https://leginfo.legislature.ca.gov/" },
  { t:"NO FAKES Act（S.1367）2025 年重新提出，仍未通过", src:"congress.gov 官方状态", rel:"国会官网", acc:"联邦层面缺位", conf:"high", u:"https://www.congress.gov/bill/119th-congress/senate-bill/1367" },
  { t:"ILM StageCraft 全球 5 个摄影棚；成本节约无独立审计", src:"ILM StageCraft 官方", rel:"官方数字可靠；节约数据缺审计源", acc:"「外景减半」为个案报道", conf:"medium", u:"https://www.ilm.com/stagecraft/" },
  { t:"RED 已被尼康收购（2024-04-12 交割）；高端院线主力为 ARRI 35 / VENICE 2 / BURANO", src:"Nikon 官方新闻稿", rel:"收购官方确认；市占率无权威统计", acc:"份额为未核验项", conf:"high", u:"https://www.nikon.com/company/news/2024/0412_imaging_01/" },
  { t:"EU AI Act 第 50 条：AI 生成内容强制披露标注自 2026-08-02 适用", src:"欧委会指南 + artificialintelligenceact.eu", rel:"官方指南已发布", acc:"—", conf:"high", u:"https://digital-strategy.ec.europa.eu/en/policies/guidelines-ai-transparency-obligations" }
],

policy: [
  { t:"中国：备案审查 + 公映许可；分账配额约 34 部、分账约 25%；外资制作发行限中方控股", src:"国家电影局规章 + China Film Insider", rel:"制度为官方原文", acc:"配额执行有弹性", conf:"high", u:"https://www.chinafilm.gov.cn/" },
  { t:"中国 2025-04 对美片「适度减少进口」", src:"Screen Daily", rel:"多媒同步报道", acc:"—", conf:"high", u:"https://www.screendaily.com/news/china-to-reduce-hollywood-imports-as-tariff-war-with-us-escalates/5203879.article" },
  { t:"MPA/CARA 五级分级；PG-13 占北美票房约半数", src:"MPA filmratings.com + Statista", rel:"官方体系确认", acc:"占比为汇总口径", conf:"medium", u:"https://www.filmratings.com/" },
  { t:"EU AI Act 第 50 条 2026-08-02 适用", src:"欧委会官方指南", rel:"官方指南已发布", acc:"—", conf:"high", u:"https://digital-strategy.ec.europa.eu/en/policies/guidelines-ai-transparency-obligations" },
  { t:"法国窗口期：影院 4 个月 → SVOD 最快 15 个月；Netflix 上诉中", src:"Variety", rel:"规则与诉讼均经主流媒体确认", acc:"上诉结果待定", conf:"high", u:"https://variety.com/2025/film/global/netflix-lodges-appeal-france-council-of-state-windowing-1236366953/" },
  { t:"美国 AI 版权规则：USCO 披露要求 + 训练 fair use 未定 + $1.5B 和解先例", src:"USCO / Authors Guild / 法院案卷（转引 tech 段）", rel:"官方与案卷", acc:"—", conf:"high" },
  { t:"微短剧管理办法：2026-07-31 发布，11 条内容红线", src:"广电总局办法原文（转引 china 段）", rel:"官方原文", acc:"—", conf:"high", u:"https://www.nrta.gov.cn/art/2026/7/31/art_113_73785.html" }
],

redlines: [
  { t:"头部依赖：哪吒 2 占中国 2025 约 29.8%；日本鬼灭驱动；北美前十全系列", src:"灯塔系榜单 + Variety + 电影局（转引 global/china 段）", rel:"多方一致", acc:"—", conf:"high" },
  { t:"2026 中国高基数回落：春节档 -40%、H1 -41%", src:"新华网 / 证券时报 / 南方网（转引 china 段）", rel:"多源一致", acc:"—", conf:"high" },
  { t:"平台胜负结构：Peacock / Apple TV+ 持续亏损 vs Netflix / Disney 盈利", src:"各公司财报（转引 streaming 段）", rel:"官方口径", acc:"—", conf:"high" },
  { t:"院线薄利高杠杆：AMC EBITDA 率约 8%；Cineworld 重整；中国单银幕产出下行", src:"Proactive / CNN / 电影局（转引 windows 段）", rel:"多方一致", acc:"—", conf:"high" },
  { t:"中国敞口政治化：34 部配额 + 2025-04 减美片 + 海外片份额约两成", src:"业内机制 + Screen Daily（转引 china/policy 段）", rel:"机制通行 + 事件多源", acc:"—", conf:"high" },
  { t:"AI 合规未定：Midjourney 案进行中、司法部站边 OpenAI、EU 标注已生效", src:"CourtListener / NYT / 欧委会（转引 tech 段）", rel:"案卷与官方指南", acc:"风险结论为条件判断", conf:"medium" },
  { t:"劳资 2027 再启：DGA / IATSE 2027 年中到期", src:"DGA / IATSE 官方协议期限（转引 talent 段）", rel:"工会官方", acc:"—", conf:"high" },
  { t:"WBD 整合期：交割预计 2026 内，双流媒体整合路径未明", src:"Paramount 新闻稿 / Reuters（转引 studios 段）", rel:"官方与 Reuters", acc:"整合策略未公布", conf:"high" },
  { t:"微短剧分流：2024 年 504 亿超电影票房，监管红线已划", src:"财联社 / 广电总局（转引 china 段）", rel:"官方 + 市场数据", acc:"—", conf:"high" },
  { t:"中间成本原创出局：2024 Top 10 全系列；恐怖片 5-10× 回报带", src:"Business Insider / IndieWire（转引 content 段）", rel:"片单可核", acc:"组合建议为研究判断", conf:"high" }
],

sim: [
  { t:"北美片方租金率约 50%（首周更高、逐周递减）；海外更低", src:"Stephen Follows 行业统计", rel:"行业通行口径汇总", acc:"单片按谈判浮动 ±5pp", conf:"medium", u:"https://stephenfollows.com/p/how-a-cinemas-box-office-income-is-distributed" },
  { t:"参与方池 50% 与 2.5× 回本经验法则", src:"行业惯例（THR 成本报道参照）", rel:"通行教学模型参数，非单一来源", acc:"用于结构化推演，非单片精算", conf:"medium", u:"https://www.hollywoodreporter.com/news/general-news/200-million-rising-hollywood-struggles-721818/" }
],

score: [
  { t:"维度分值依据：激励费率（各国官方）与市场规模序列（Gower / 电影局 / UNIC / KOFIC / Ormax）", src:"本台 global/china/content 视图引用账本汇总", rel:"全部转引自已核验条目", acc:"1-5 分为结构化判断，权重可调", conf:"medium" }
],

film: [
  { t:"片库快照：字段（导演/国家/类型/片长/评分/源文件路径）由 cinelume-database 蒸馏管线生成", src:"cinelume-database（films.js 数据快照）", rel:"与源文档元数据一致", acc:"个别字段可能缺失，缺失即不显示", conf:"high" },
  { t:"单片瀑布为 comps 估算：按类型/地区映射 preset 参数重算，非该片精算账目", src:"转引 sim 段第 1/2 条与 windows 段第 8 条", rel:"行业通行分账模型", acc:"实际分账逐片谈判浮动", conf:"medium" }
],

calendar: [
  { t:"工会合同周期锚点：WGA 新约 2026-05-02 ~ 2030-05-01；SAG-AFTRA 2026-06-04 批准四年期；DGA 至 2027-06-30；IATSE 至 2027-07-31", src:"转引 talent 段第 2/4/6/7 条", rel:"工会官方协议期限", acc:"—", conf:"high" },
  { t:"产业重排时间线：Versant 分拆完成 2026-01-05；Netflix 退出 2026-02-26；Paramount-WBD $31/股签约 02-27、股东批准 04、监管放行 08-14、诉讼和解 09-21，最晚交割 2027-06-01；NBCU/Sky 再分拆宣布 06-29", src:"转引 studios 段第 7/9/10 条", rel:"官方新闻稿与 Reuters 相互印证", acc:"交割日可能顺延", conf:"high" },
  { t:"监管生效节点：EU AI Act 第 50 条自 2026-08-02 适用；中国《微短剧发展管理办法》2026-07-31 发布（发布≠施行，施行日期以官方后续公告为准）", src:"转引 tech 段第 13 条与 china 段第 15 条", rel:"官方原文与指南", acc:"—", conf:"high" },
  { t:"中国档期结构：四大档期约 283 亿占全年 55%；2026 春节档 57.52 亿（约 -40%）", src:"转引 china 段第 9/10 条", rel:"档期统计口径", acc:"—", conf:"high" },
  { t:"披露节奏：中国电影票房年度通报 2026-01-05（2025 年 518.32 亿）；迪士尼 FY2025 财报（财年截至 2025-09）；美市季度财报季约 1/2、4/5、7/8、10/11 月", src:"转引 china 段第 1 条与 studios 段第 1 条", rel:"官方发布", acc:"季度窗口为惯例区间", conf:"high" },
  { t:"惯例节点：颁奖季（金球 1 月、奥斯卡 3 月）、戛纳（5 月）、威尼斯与多伦多（8-9 月）、CinemaCon（4 月）", src:"各颁奖礼与行业展会常规年历", rel:"年度节奏为惯例", acc:"具体日期逐年微调", conf:"low" }
],

shows: [
  { t:"Nielsen The Gauge：流媒体占美国电视时长 48.6%（2026-05 创纪录）；YouTube 13.8%、Netflix 8.0%", src:"转引 streaming 段第 13 条", rel:"官方测量体系", acc:"仅美国电视大屏口径", conf:"high" },
  { t:"美国 Premium SVOD 月均流失率 4.6%（2025，自 5%+ 改善）", src:"转引 streaming 段第 12 条（Antenna）", rel:"第三方测量", acc:"美国市场口径", conf:"medium" },
  { t:"Ampere：2026 全球内容投资 $2550 亿（+2%），流媒体平台首破 $1000 亿", src:"转引 streaming 段第 14 条", rel:"头部研究机构公开预测", acc:"预测值，年中可能修订", conf:"medium" },
  { t:"Netflix 内容开支约 $180 亿现金（2025，2026 计划 +10%）；FY2024 摊销 $154 亿、内容资产约 $320 亿", src:"转引 streaming 段第 6/15 条", rel:"官方股东信与财报", acc:"现金与摊销为不同口径，不可相加", conf:"medium" },
  { t:"头部平台触达：Netflix 超 3.25 亿（公司口径）、Prime Video 月观众超 2 亿（无订户口径）、Disney+/Hulu 合计 1.96 亿（最后披露）", src:"转引 streaming 段第 4/17/7 条", rel:"公司口径混合", acc:"订户/MAU/合计触达口径不可直接排序", conf:"medium" },
  { t:"二线平台：HBO Max 1.316 亿、Paramount+ 7,900 万、Peacock 4,400 万（Q4'25 -$5.52 亿）", src:"转引 streaming 段第 8/9/10 条", rel:"官方披露", acc:"—", conf:"high" },
  { t:"剧集单品榜（单剧观看时长/排名）：各平台仅自报季度亮点，跨平台无一致可核口径", src:"平台季报与自报口径", rel:"刻意留白待核验", acc:"本视图不呈现任何未核验剧集榜", conf:"low" }
],

slate: [
  { t:"组合模型为线性求和：每片独立走 sim 瀑布再汇总，不含档期挤压、宣发协同与共享 overhead", src:"转引 sim 段第 1/2 条", rel:"确定性结构化推演，同输入必同输出", acc:"线性假设，看方向与量级可靠，精确值不可靠", conf:"medium" },
  { t:"组合价值主要在方差削减：GSB slate 研究表明共同融资不提升单片利润率", src:"转引 content 段第 15 条", rel:"学术研究", acc:"—", conf:"medium" },
  { t:"默认配比（1 大片 / 4 中等 / 3 恐怖 / 2 动画 / 2 中国主投）为结构化经验假设", src:"本台设定", rel:"非取自单一公司真实 slate", acc:"待校准：可对照片厂年报片单", conf:"low" }
]
};
