# 法规逐文件核验状态表

> **范围**：本表跟踪 `laws/` 根目录下的中国法律法规（187 部，flat）与 `judicial-interpretations/` 司法解释（5 件）。
> 后续引入的美国/英国/香港法律位于 `laws/us/`、`laws/uk/`、`laws/hk/` 子目录，
> 各自的核验状态由对应法域的 VERIFICATION_STATUS.md 维护（us/uk 为机器抓取未经人工核验，hk 为骨架）。

- 生成时间：2026-06-04（存量表）/ 2026-07-30（深度导读版与司法解释增量）
- 核验基准：国家法律法规数据库（flk.npc.gov.cn）；司法解释以最高法/最高检官网为准
- 状态含义：`一致`=已同步或确认与官方一致；`深度导读版`=结构总览+核心条文释义+实务衔接已就绪，全文待官方核验补录；`待复核`=需人工复核；`frontmatter已标准化`=元数据字段完整、内容待人工复核；`已废止`=已失效（见 [REPEALED.md](./REPEALED.md)）
- 当前进度：5 部核心法律已核验一致，35 部深度导读版（2026-07 新增），5 件司法解释（深度导读版），其余 frontmatter 已标准化（内容待人工复核）
- 核验优先级：P0（刑法、民法典、诉讼法等核心法律）> P1（常用行政法规）> P2（部门规章）> P3（专题法律汇编）
- 自动监控：`python3 scripts/monitor-law-updates.py`（或 `make monitor`）扫描生效日/待核验/观察清单，月度 CI 自动开 issue 提醒

## 深度导读版清单（2026-07-30 新增 35 部，status 均为"深度导读版（待官方核验补录）"）

- **P0 宪法与核心部门法（13 部）**：宪法、香港基本法、澳门基本法、反分裂国家法、反垄断法、著作权法、国家安全法、海关法、法官法、检察官法、反有组织犯罪法、土地管理法、突发事件应对法
- **P1 政法（8 部）**：监察官法、公职人员政务处分法、反家庭暴力法、妇女权益保障法、反间谍法、国旗法、国徽法、爱国主义教育法
- **P1 教科文卫（6 部）**：高等教育法、教师法、职业教育法、学位法、科学技术进步法、文物保护法
- **P1 资源环境（3 部）**：城乡规划法、能源法、水法
- **P1 财税金融（5 部）**：增值税法、印花税法、关税法、会计法、城市维护建设税法
- **司法解释（5 件，`judicial-interpretations/`）**：最高法刑事诉讼法解释、两高贪污贿赂案件解释、两高一部电信网络诈骗意见、民法典婚姻家庭编解释一/解释二

> 完整待核验清单与到期提醒以 `make monitor` 实时输出为准；已废止法律与司法解释见 [REPEALED.md](./REPEALED.md)。

以下为 2026-06-04 存量批次逐文件状态表（未含上述新增文件）：

| 本地文件 | 法规名称 | 状态 | 官方链接 | 备注 |
|---|---|---|---|---|
| `不动产登记暂行条例.md` | 不动产登记暂行条例 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff808181966737700196a9f2440b35f3 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国专利法.md` | 中华人民共和国专利法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff808081752b7d430175e4651cbd1547 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国专属经济区和大陆架法.md` | 中华人民共和国专属经济区和大陆架法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5eaf60203 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国个人信息保护法.md` | 中华人民共和国个人信息保护法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8081817b6472a3017b656cc2040044 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国个人所得税法.md` | 中华人民共和国个人所得税法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf724bd0609 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国个人独资企业法.md` | 中华人民共和国个人独资企业法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf609680235 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国中医药法.md` | 中华人民共和国中医药法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf8382809ab | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国中国人民银行法.md` | 中华人民共和国中国人民银行法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf6200302cb | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国义务教育法.md` | 中华人民共和国义务教育法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f210efccb17b9 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国乡村振兴促进法.md` | 中华人民共和国乡村振兴促进法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff80818178efe3620179206d421428ce | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国产品质量法.md` | 中华人民共和国产品质量法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f1d6dfd7614d3 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国人民警察法.md` | 中华人民共和国人民警察法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf74cef06a9 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国人民调解法.md` | 中华人民共和国人民调解法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf7105c05af | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国仲裁法.md` | 中华人民共和国仲裁法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=58d7569a322b4eca9b22feaa4f5d7d4f | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国价格法.md` | 中华人民共和国价格法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5e05801ef | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国企业国有资产法.md` | 中华人民共和国企业国有资产法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf653fb03c5 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国企业所得税法.md` | 中华人民共和国企业所得税法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f2106acd11784 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国企业破产法.md` | 中华人民共和国企业破产法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf63c7c0343 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国传染病防治法.md` | 中华人民共和国传染病防治法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8081819667441b019686946a752bbd | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国体育法.md` | 中华人民共和国体育法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff808181818e90e701819485a96c0192 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国保险法.md` | 中华人民共和国保险法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf7c4060811 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国信托法.md` | 中华人民共和国信托法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf60e1d0271 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国公共文化服务保障法.md` | 中华人民共和国公共文化服务保障法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf8399c09b5 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国公务员法.md` | 中华人民共和国公务员法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f20e4396a16fb | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国公司法.md` | 中华人民共和国公司法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8081818c9108eb018cb6922f750c07 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国公证法.md` | 中华人民共和国公证法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf8688a0a5f | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国兵役法.md` | 中华人民共和国兵役法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8081817b637904017b63a8db4f001b | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国军事设施保护法.md` | 中华人民共和国军事设施保护法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff80818179f5dd9f0179f8a44bec063e | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国农产品质量安全法.md` | 中华人民共和国农产品质量安全法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff80818182cf5d600182fd5d77dd23cf | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国农村土地承包法.md` | 中华人民共和国农村土地承包法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f2104531f1774 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国出境入境管理法.md` | 中华人民共和国出境入境管理法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf73ebd064f | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国刑事诉讼法.md` | 中华人民共和国刑事诉讼法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f1d1b81b01351 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国刑法.md` | 中华人民共和国刑法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff808181796a636a0179822a19640c92 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国动物防疫法.md` | 中华人民共和国动物防疫法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8080817703add2017737395a973e31 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国劳动争议调解仲裁法.md` | 中华人民共和国劳动争议调解仲裁法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf64f28039d | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国劳动合同法.md` | 中华人民共和国劳动合同法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf74d7106b3 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国劳动合同法实施条例.md` | 中华人民共和国劳动合同法实施条例 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f40927caf049c | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国劳动法.md` | 中华人民共和国劳动法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f20f16ee11737 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国医师法.md` | 中华人民共和国医师法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8081817b6450e6017b657ba9500116 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国反不正当竞争法.md` | 中华人民共和国反不正当竞争法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff808181971552b40197b1016efc5437 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国反洗钱法.md` | 中华人民共和国反洗钱法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff808181927b2d1a01930c84b1c96d8b | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国合伙企业法.md` | 中华人民共和国合伙企业法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf63dce034d | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国商业银行法.md` | 中华人民共和国商业银行法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf7eba9086b | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国商标法.md` | 中华人民共和国商标法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f217645451b35 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国噪声污染防治法.md` | 中华人民共和国噪声污染防治法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8081817dea9c18017deb70ddc70131 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国固体废物污染环境防治法.md` | 中华人民共和国固体废物污染环境防治法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff808081729c65d801729d455fad04be | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国国家赔偿法.md` | 中华人民共和国国家赔偿法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf74c26069f | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国国际刑事司法协助法.md` | 中华人民共和国国际刑事司法协助法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f1d44e17e1415 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国土壤污染防治法.md` | 中华人民共和国土壤污染防治法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf8bb110b8b | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国城市房地产管理法.md` | 中华人民共和国城市房地产管理法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f462c6cc8280c | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国基本医疗卫生与健康促进法.md` | 中华人民共和国基本医疗卫生与健康促进法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff80808171e9e18101727e38094d7e07 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国大气污染防治法.md` | 中华人民共和国大气污染防治法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f1cd378361155 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国契税法.md` | 中华人民共和国契税法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff808081736ba7420173e71ef7563753 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国安全生产法.md` | 中华人民共和国安全生产法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8081817a66b816017a7956b7db0ad4 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国审计法.md` | 中华人民共和国审计法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8081817d99a43a017dbd2663521c3f | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国审计法实施条例.md` | 中华人民共和国审计法实施条例 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f40d64b350674 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国对外关系法.md` | 中华人民共和国对外关系法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff80818188d7430b0189019c15ee0943 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国对外贸易法.md` | 中华人民共和国对外贸易法 | 一致 | https://flk.npc.gov.cn/detail?id=f99c412df98b4ea396d6709c78703111 | 已同步至官方最新版本（来源：lawtext/laws 对应最新 id） |
| `中华人民共和国广告法.md` | 中华人民共和国广告法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8081817ab231eb017abd6bd860052d | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国建筑法.md` | 中华人民共和国建筑法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f21740ae61b10 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国引渡法.md` | 中华人民共和国引渡法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf60bd90253 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国律师法.md` | 中华人民共和国律师法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf867e80a55 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国招标投标法.md` | 中华人民共和国招标投标法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf88f170b31 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国招标投标法实施条例.md` | 中华人民共和国招标投标法实施条例 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f410aac441307 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国政府信息公开条例.md` | 中华人民共和国政府信息公开条例 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8080816f3e98bd016f41f2862e0211 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国政府采购法.md` | 中华人民共和国政府采购法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf77e170753 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国政府采购法实施条例.md` | 中华人民共和国政府采购法实施条例 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f41290bbc1a76 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国教育法.md` | 中华人民共和国教育法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8081817ab22b8a017abd777cdc05d8 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国数据安全法.md` | 中华人民共和国数据安全法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff80818179f5e0800179f885c7e70392 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国无障碍环境建设法.md` | 中华人民共和国无障碍环境建设法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff80818188d7430b0189018493370940 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国期货和衍生品法.md` | 中华人民共和国期货和衍生品法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff808181802d2853018044c12f9d070c | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国未成年人保护法.md` | 中华人民共和国未成年人保护法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8081818f197cf001905e567af635a0 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国标准化法.md` | 中华人民共和国标准化法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf876430a91 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国森林法.md` | 中华人民共和国森林法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff80808171e9e18101727e5543627f52 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国民事诉讼法.md` | 中华人民共和国民事诉讼法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8081818a21dc13018b425303b7086d | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国民法典.md` | 中华人民共和国民法典 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff808081729d1efe01729d50b5c500bf | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国水污染防治法.md` | 中华人民共和国水污染防治法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf8504509fb | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国治安管理处罚法.md` | 中华人民共和国治安管理处罚法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff80818197af9ccc0197b159c38a0408 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国法律援助法.md` | 中华人民共和国法律援助法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8081817b6472a3017b6577820f0061 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国海商法.md` | 中华人民共和国海商法 | 一致 | https://flk.npc.gov.cn/detail?id=1349e6aadd4947fe83ff811739825d3c | 已同步至官方最新版本（来源：lawtext/laws 对应最新 id） |
| `中华人民共和国消费者权益保护法.md` | 中华人民共和国消费者权益保护法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf7670606ef | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国消费者权益保护法实施条例.md` | 中华人民共和国消费者权益保护法实施条例 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff808181927f09310192c2f4cd777281 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国渔业法.md` | 中华人民共和国渔业法 | 一致 | https://flk.npc.gov.cn/detail?id=e29e88f12bc041d48b8b9086c4a4ece7 | 已同步至官方最新版本（来源：lawtext/laws 对应最新 id） |
| `中华人民共和国湿地保护法.md` | 中华人民共和国湿地保护法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8081817d99a651017deb6fd24533af | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国特种设备安全法.md` | 中华人民共和国特种设备安全法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf74ede06c7 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国环境保护法.md` | 中华人民共和国环境保护法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf76c1d0717 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国环境影响评价法.md` | 中华人民共和国环境影响评价法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f20e89eff170a | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国生物安全法.md` | 中华人民共和国生物安全法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8081818d6a424b01905e5e6b702e66 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国电子商务法.md` | 中华人民共和国电子商务法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf8af050b81 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国畜牧法.md` | 中华人民共和国畜牧法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff808181841250d10184281982050f7f | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国监察法.md` | 中华人民共和国监察法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff808181944069720194960dcea345a2 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国监狱法.md` | 中华人民共和国监狱法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf745870677 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国矿产资源法.md` | 中华人民共和国矿产资源法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff808181927b2d1a01930c4a79406d06 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国矿山安全法.md` | 中华人民共和国矿山安全法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf6b19e04f1 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国社会保险法.md` | 中华人民共和国社会保险法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f210989b9179a | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国社区矫正法.md` | 中华人民共和国社区矫正法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff80808171e9e18101727e4443b37e86 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国票据法.md` | 中华人民共和国票据法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf62b2a02df | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国禁毒法.md` | 中华人民共和国禁毒法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf64d550393 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国种子法.md` | 中华人民共和国种子法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8081817f072a2e017f0b66fb640166 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国税收征收管理法.md` | 中华人民共和国税收征收管理法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf78cff0785 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国立法法.md` | 中华人民共和国立法法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff808181865edc140186d9d6f1cb2503 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国统计法.md` | 中华人民共和国统计法 | 一致 | https://flk.npc.gov.cn/detail?id=ff808181927b2d1a019289f0860a0405 | 已同步至官方最新版本（来源：lawtext/laws 对应最新 id） |
| `中华人民共和国统计法实施条例.md` | 中华人民共和国统计法实施条例 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f413251961c66 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国网络安全法.md` | 中华人民共和国网络安全法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=021e7d7684474107b8f3febbb1c4f8b5 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国老年人权益保障法.md` | 中华人民共和国老年人权益保障法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f20f4bf851746 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国职业病防治法.md` | 中华人民共和国职业病防治法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f212ea20a17f8 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国节约能源法.md` | 中华人民共和国节约能源法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f1cfbf44a1258 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国草原法.md` | 中华人民共和国草原法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8081817ab22b8a017abd5ad286057a | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国行政处罚法.md` | 中华人民共和国行政处罚法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8080817703add20177373df6a43e33 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国行政复议法.md` | 中华人民共和国行政复议法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8081818a21e6c3018a508d491a0c98 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国行政复议法实施条例.md` | 中华人民共和国行政复议法实施条例 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8080816f3e9784016f41fefee7026d | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国行政强制法.md` | 中华人民共和国行政强制法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf72f7a0613 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国行政许可法.md` | 中华人民共和国行政许可法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f216bf96b1ae6 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国行政诉讼法.md` | 中华人民共和国行政诉讼法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf858550a0f | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国计量法.md` | 中华人民共和国计量法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f1cf499ff11eb | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国证券投资基金法.md` | 中华人民共和国证券投资基金法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf795800799 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国证券法.md` | 中华人民共和国证券法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff80808171e9e18101727e32b94d7de6 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国道路交通安全法.md` | 中华人民共和国道路交通安全法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8081817ab231eb017abd617ef70519 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国道路交通安全法实施条例.md` | 中华人民共和国道路交通安全法实施条例 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f40f566c10e23 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国野生动物保护法.md` | 中华人民共和国野生动物保护法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff80818185567186018562ddd6a70690 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国银行业监督管理法.md` | 中华人民共和国银行业监督管理法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf6442e0361 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国长江保护法.md` | 中华人民共和国长江保护法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff80808175265dd40176a89126662863 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国青藏高原生态保护法.md` | 中华人民共和国青藏高原生态保护法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff808181865ee3360187bdb3430e764c | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国预备役人员法.md` | 中华人民共和国预备役人员法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff80818185567186018561163b860552 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国预算法.md` | 中华人民共和国预算法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f212401b317cc | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国食品安全法.md` | 中华人民共和国食品安全法 | 一致 | https://flk.npc.gov.cn/detail?id=7b5a76d0461745a08d3f964916b87ef3 | 已同步至官方最新版本（来源：lawtext/laws 对应最新 id） |
| `中华人民共和国黄河保护法.md` | 中华人民共和国黄河保护法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff808181841257210184280f88620ee0 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `中华人民共和国黑土地保护法.md` | 中华人民共和国黑土地保护法 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff808181818e90e70181947372d60184 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `住房公积金管理条例.md` | 住房公积金管理条例 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f40fc7b680ff2 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `失业保险条例.md` | 失业保险条例 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f40f8971f0ef3 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `女职工劳动保护特别规定.md` | 女职工劳动保护特别规定 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f410f1ed51451 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `婚姻法-民法典第五编-婚姻家庭.md` | 婚姻家事相关规范（民法典第五编） | 待复核 | - | 缺少 id，需人工核验 |
| `工伤保险条例.md` | 工伤保险条例 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f40d5bc0f0659 | 待复核（受官网反爬影响，自动核验稳定性不足） |
| `物业管理条例.md` | 物业管理条例 | frontmatter已标准化 | https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f40daebf30779 | 待复核（受官网反爬影响，自动核验稳定性不足） |
