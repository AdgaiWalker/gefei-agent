---
name: gefei-keyword-discovery
description: |
  当不知道做什么站、要找新词/蓝海词/有搜索需求的关键词、某个新模型/新游戏/新梗火了想蹭、或想从同行/竞品发现机会时使用。产出带来源和趋势的候选词清单。判断某个具体词值不值得做请用 gefei-keyword-evaluation。
metadata:
  cangjie.generated-by: cangjie-tools v2.5.0
  cangjie.capability-id: cap.gefei.keyword-discovery
  cangjie.capability-revision: 1
  cangjie.bundle-id: bundle.gefei
  cangjie.source-title: 「哥飞」公众号文章合集（2019–2026，906篇）
  cangjie.tags: 哥飞, 出海, SEO
---
<!-- capability_id: cap.gefei.keyword-discovery | revision: 1 | status: active -->

# 找新词与找需求：从共识里挖有人搜、少人做的词

> **数据时效规则（2026-10-28 加，采纳 X 用户 @growaiskills 的反馈）**：本卡的方法可以复用，但引用原文里的搜索量、KD/竞争、CPC、价格、收入、外链数等都是**当时的历史数据**，出处旁已标原文发布日期。下结论前要按当前重查：近期搜索量（Google Trends / Ads 关键词规划师）、当前搜索结果页前 10、当前竞品价格；必要时注明适用条件（时间、市场/语种、站点类型）。数据对不上时，以重查结果为准，方法不变。

## R — 原文 (Reading)

> 新词竞争度低，参与竞争的网站少，大家都在同一条起跑线上，所以你只要……做到比你的竞争对手更好，谷歌就会把你排到前面。
>
> — 哥飞，《新网站上线最快多久能从谷歌获取搜索流量？》(20230904)

> 搜索量来自于共识。
>
> — 哥飞，《【哥飞SEO理论】搜索量来自于共识》(20250421)

## I — 方法论骨架 (Interpretation)

需求 = 有足够多人用**同一种表达**去搜（共识），而参与竞争的网页还少。找词就是系统地扫描"新出现的共识"：

- **新词**：出现不超过约 12 个月（谷歌趋势看起点）；谷歌称每天约 15% 搜索是新的，新需求源源不断。
- **蓝海词**：不新，但 intitle 供应量少、热度在涨（交给判词卡量化）。
- **渠道（由易到难）**：
  1. 谷歌趋势：看"上升"相关查询、和基准词（如 GPTs）对比热度、拉长时间看起点与季节性；
  2. 种子词根组合：Generator / Converter / Calculator / Checker / Maker / Translator 等"财富密码"词根 + 新事物名（新模型、新游戏、新梗）；
  3. 站找站 / 站找词 / 词找站 / 词找词：从好站的相似站、出站域名、排名词扩展；
  4. Sitemap 盯同行：5–20 个活跃同行的 sitemap 定期 diff，新 URL 就是别人刚发现的词；
  5. 看正在投广告的产品：Similarweb 付费词里的需求词 + 落地页成交路径 = 被验证的可付费需求；
  6. 下拉框、YouTube/TikTok/Pinterest、Reddit 等用户表达。
- 动手前三查：需求是否明确？现有结果是否已经满足？我能否做得更好/更快？

### 补充（来源：GitHub [hlwhut225/gefei-knowledge-base](https://github.com/hlwhut225/gefei-knowledge-base)，2026-10-27 整理）
- **谷歌趋势找新词（哥飞小课堂 2024-08-13）**：判新词时依次看 30 天、90 天、12 个月、5 年曲线，曲线起点就是该词的出现日期，30 天内出现最好。扩词时输入词根，选全球、最近 7 天，看"相关查询"，也留意拼写错误词（ChatTTS→ChaTTS）；用产品名或品类名递归扩（AI Music→udio→suno）；可以接 Google Trends API 自动化；在"网站↔词↔更多词↔更多网站"之间循环。来源：https://github.com/hlwhut225/gefei-knowledge-base 路径 jinjiejiaocheng/06-guge-qushi-zhao-xinci.md（原文发布 2024-08-13）
- **根词列表维护（群友"睡觉想飞"整理哥飞"8 种找词方式"，2025-04-13，转述）**：把可能的根词存成列表，按 7 天或 30 天周期去 Trends 查，能扩出新词的保留，否则淘汰。已在公众号公开、域名已被大量注册的词不建议做。来源：https://github.com/hlwhut225/gefei-knowledge-base 路径 xuqiuwajue/19-xiaobai-zenme-zhaoci.md（原文发布 2025-04-13）（"8 种找词方式"的原文 web.cafe/tutorial/detail/lmlpg7ae96 未见于任何仓库）
- **时间分配（群友卡诺转述哥飞，2024-12-27）**：约 40% 时间挖需求、20% 开发、40% 推广做外链。来源：https://github.com/hlwhut225/gefei-knowledge-base 路径 xuqiuwajue/18-manyou-zhao-ci-sop.md（原文发布 2024-12-27）

### 补充·第二批（来源：GitHub [hlwhut225/gefei-knowledge-base](https://github.com/hlwhut225/gefei-knowledge-base)，小课堂与案例拆解，2026-10-27 整理）
- **新词玩法的三个层级（小课堂 2025-08-10）**：初级是跟进，别人上什么页面你就上什么；中级是预测，提前注册可能会火的词并占坑；高级是创造，自己造出新词再拿走大部分流量（higgsfield 的 Earth Zoom Out）。来源：https://github.com/hlwhut225/gefei-knowledge-base 路径 judgeKey/54-i33t7dyhxb.md（原文发布 2025-10-10）
- **新词由社交媒体造（案例 2024-12-08）**：关注 TikTok 等社交媒体可以发现新词。来源：https://github.com/hlwhut225/gefei-knowledge-base 路径 judgeKey/28-08zfe1fbve.md（原文发布 2025-10-29）
- **从大站关键词和改版史里找词（案例 2025-01-14）**：研究有流量网站的关键词列表；从任意关键词的搜索结果里，都可能挖到值得研究的网站。来源：https://github.com/hlwhut225/gefei-knowledge-base 路径 judgeKey/45-qxza0rekyl.md（原文发布 2025-10-11）
- **挖需求方法汇总（小课堂《再聊挖掘需求的方法》）**：① 词根扩展（51 个词根 × Semrush Keyword Magic Tool 筛选，再用 Trends 和 Ads 规划师核实搜索量）；② 查 SEO 大站的流量关键词，重点看"别人只靠内页就拿下"的词，以及 Similarweb 里"新获得点击"的页面；③ 谷歌下拉词；④ 把前三种组合起来循环；⑤ 看有人持续在投广告的关键词（qr code generator 案例，"别人一直投广告，说明一直在赚钱"）；⑥ 从变现角度找正在赚钱的网站（见 gefei 路由下的竞品与收入侦察卡）。来源：https://github.com/hlwhut225/gefei-knowledge-base 路径 jinjiejiaocheng/08-zailiao-wajue-xuqiu-fangfa.md（原文发布 2024-08-13）

### 补充（来源：公开流传的哥飞群聊截图 2026-10-04 / 2026-10-22，2026-10-27 整理）
- **新词机会的量级**：谷歌官方口径是每年 5 万亿次搜索，其中每天有 15% 的搜索是全新的。他保守按其中 10% 是全新关键词来算：50000 亿 × 0.15 × 0.1 = 750 亿次每年，约合每天 2 亿次新词搜索。社群从 2023 年 11 月起，每个月的新词新站比赛都有网站拿到流量，他用这一点反驳"新词新站不长久"的说法。来源：公开流传的哥飞群聊截图 2026-10-22
- **ChatGPT 同样需要新词**："ChatGPT 也一样需要回答最新的问题，于是我们同样去做新词新站。"来源：公开流传的哥飞群聊截图 2026-10-04


### 哥飞本人仓库补充（来源：GitHub [qiayue/OpenGeFei](https://github.com/qiayue/OpenGeFei)，2026-10-27 整理）
> 来源优先级：**一手（哥飞本人仓库 qiayue/OpenGeFei，commit 4b9243a，2026-09-27 14:04 UTC+8）> 会员/群友整理**。与本卡旧内容冲突时以本节为准。guide/ 为哥飞整理的教程（无单独日期，以 commit 日期计）；stories/、wall/ 中群友内容仍属群友经验。路径均相对仓库 https://github.com/qiayue/OpenGeFei。
- **Google Trends 找词流程（guide/04 Step 1）**：全球、7/30/90 天，相关查询切到“上升”，看 Breakout；陌生词点“探索”拉长到 12 个月/5 年；一个词带出一串词（TTS→ChatTTS/拼错的 ChaTTS；AI Music→udio→suno）。也可不输词只选分类看上升查询。
- **判断出现时间（2023-11-16）**：曲线从 0 抬起的日期即出现时间；超过 12 个月不算新词；老词热度暴涨≠新词（Ghibli 例，真正新词是 chat gpt ghibli）。Ads 规划师查不到历史也说明是新词；Semrush 对新词数据滞后（articles/02-keywords/2023-11-16-哥飞教你一招判断关键词出现时间…md）。
- **51 个财富密码词根批量拓词**（articles/02-keywords/2023-09-12-【收藏】51个挖掘需求时能用得上的财富密码关键词…md）；trendingkeywords.net 追新词（2024-06-24）。
- **先发优势（2025-03-18）**：“尽快发布，比尽善尽美更好”，最简形态可以只是一个 html；支付登录不是上线必须。blockblastsolver.com 案例：词火前已上线，DR20/43 引用域名打赢 DR21/145 的 .org（articles/02-keywords/2025-03-18-新词来了时…md；2025-02-22-案例演示…md）。
- **最高境界是自己推起一个词**（articles/01-direction/2025-08-11-成功商业模式-=-产品力-×-共识力…md）；热点过去余量仍可吃很久（2025-02-28）。
- **老词长尾**：Semrush 变体/问题/相关词；下拉词与相关搜索收窄；保小图大（兄弟词→父词）；“A+变量”模板词（xx near me、books in order、distance from A to B）；“农村包围城市”1 万小词×10 访问/天（2023-12-11）（guide/04 Step 9）。
- 新手追热点追新词，老手做难而正确的事（articles/02-keywords/2025-02-28-…md）。

### 公众号补充（2026-11-06/11-08 文章，2026-11-09 整理）
- **新词源头在社媒**：找新词的源头在推特、TikTok 这些社交媒体，谷歌趋势会晚几天；三年前的“找新词”策略在 ChatGPT 上一样有效。来源：公众号《哥飞联合谷歌等一起在上海办了一场 AI 出海与增长探索峰会》(20261106，只取哥飞本人分享部分；其他嘉宾内容不并入)

### 补充（来源：GitHub [gangbo/gefei-make-money](https://github.com/gangbo/gefei-make-money)，2026-11-09 整理）
- **哥飞 SEO 工具箱（seo.web.cafe）**（非哥飞原话/学员整理）：学员整理的 Web.Cafe 找需求工具清单里列了它，用途是从模糊概念扩展具体关键词和对标网站。工具本身是否对外开放、怎么收费未核实。来源：https://github.com/gangbo/gefei-make-money 路径 docs/00-methodology/web-cafe-demand-discovery-websites-2026-09-04.md（commit 259b753）

### 补充（来源：GitHub [gangbo/gefei-make-money](https://github.com/gangbo/gefei-make-money)，2026-11-16 整理）【学员内容】

> 【学员内容】非哥飞原话。数字是 2026-11-12 前后的公开榜单快照，下结论前须重查。完整蒸馏见 `gefei/references/practitioner/student-gangbo-2026-11.md`。

- **网页休闲游戏热度调研方法**：只写亲自打开并核对过的页面事实；Poki live / Popular、CrazyGames Hot（自称近 24 小时升温）、StatKraken 累计票、WebGameSpy 同时在线约数、itch.io 网页区要分开看，互不算同一市场。来源：https://github.com/gangbo/gefei-make-money 路径 research/notes/trending-web-casual-games-2026-11-12.md（commit 4a9859f，2026-11-13）
- **机会判断（学员结论）**：个人开发者优先「两键或一键、秒重开、十几秒内能感到核心乐趣」的轻量 HTML5，不要把「当前在线最高」（如 MineFun.io / Bloxd.io / 大 IP）当成仿做清单；「新钩子 + 门户推荐」可以几天内拉起来。来源同上。
- **商机筛选补充（学员方法）**：对候选做「Agent 替代测试」——若用户把任务交给 AI Agent 就能完成，则不宜当独立站机会；抗聊天替代 ≠ 市场有空缺 ≠ SEO 能打得进。来源：https://github.com/gangbo/gefei-make-money 路径 research/notes/opportunities-rescreen-2026-11-08.md（commit 07e5cbc，2026-11-11）

### 公众号补充（2026-11-02～12-24 文章，2026-12-29 整理）
- **新词从源头找，把信源固定下来**：Google Trends 常是第二现场。游戏词看资讯站、玩家社区、主播视频；AI 模型词看官网、博客、官方推特、开发者社区；AI 玩法词看刷屏推特和 Higgsfield 这类站。每天过一遍固定信源，记下新名词的发布时间、讨论量和现有页面，再查趋势和搜索结果。来源：公众号《我在深圳讲的19个SEO实战技巧，2026年依然有效》(20261203)
- **从自家 GSC 首页曝光里找下一个词**：首页曝光里出现了首页没讲的需求，就是新内页的候选词。操作见 `gefei-gsc-diagnosis` 同日补充。来源：公众号《【哥飞SEO教程】上不上新页面，先看 GSC 两个信号》(20261201)
- **案例里的几类需求来源**：①抢不到的热门新品（新机、游戏机、显卡），做查库存和补货提醒；②新产品、新功能周边的小需求，如 Codex 额度重置提醒；③“用户知道有问题、但说不清问题在哪”的需求，用 AI 拆细打分。来源：公众号《新iPhone到店几分钟就抢光，他做了个补货提醒网站，五周收入3.78万美元》(20261130)、公众号《专门告诉你OpenAI有没有重置Codex额度的网站，10月有300多万次访问》(20261125)、公众号《累计7.8万美元，一人做的AI发音练习站》(20261211)
- **照着已赚钱的产品找点子（StoryShort 案例）**：创始人 Samuel Rondot 先看别人晒的收入，再查流量来源：主要靠广告的复制最快，主要靠 SEO 的要等更久。来源：公众号《前验光师照着赚钱的产品做了个AI短视频工具，累计收入61.7万美元》(20261127)

> 以下为嘉宾、群友或转载稿作者的经验，非哥飞本人原话；与哥飞冲突时以哥飞为准。

- **【嘉宾 Sunday】找词循环网与五种思维**：站找词、词找站、站找站、词找词循环外扩，产出取决于圈数、起点（如 TrustMRR 上的站）和扩散方式。五种思维：找邻居、换说法、看新增、看钱、看聚合。公开词根挖挤了，就换起点，或换成“站根”：每天盯一批大站的 sitemap 新页面；也可看 vercel.app 下的新站。来源：公众号《从月入万刀跌到归零又做回去：Sunday拆解找词、选词和看站》(20261223)
- **【嘉宾「不晚」】自建词根与迁移**：把需求拆成动作、输入、输出、修饰词、人群、场景再组合；新模型出来后想它对应的老需求；看 pages.dev、workers.dev 上的高流量项目和 API 平台热门模型；把社媒上火的 APP 玩法做成网页版。他认为一个找词方法可能管不了半年。来源：公众号《做老词，什么时候都不晚！从日入万刀到长期经营，「不晚」的出海实战方法论》(20261207)
- **【作者 kristoff 复盘】顺着已验证的同类词找下一个**：看到 hotel lobby ai 有人出单后，问 AI 找同类词源头，再逐个查趋势，选中刚起量的 burning bridges ai。来源：公众号《做网站一年多只赚几百美元，这次一个新站收款超过1100美元》(20261129)

## A1 — 原文中的应用 (Past Application)

### 案例 1：小工具站上线四个多月（20250825）
- **方法论的使用**：趋势里原词已下滑，对比找到一个热度稳中有升的相关词（不算新词），intitle 供应仅 3440、月搜索 20 万、KD 7。
- **结果**：4/7 注册域名、4/10 上线，GSC 28 天点击从 10 涨到 1500。

### 案例 2：GPTsHunter（20231111）
- OpenAI DevDay 刚结束就注册域名做 GPTs 导航，一天上线单页静态站，4 天获得 33 个引用域名。新事物出现 → 词根（Hunter/Store/导航）组合 → 抢速度。

### 案例 3：共识反例（20250421）
- 自己造的品牌名没人搜；吉卜力风格（Ghibli）爆火时，大家用的表达才有量——要跟随用户的说法而不是自己命名。

## A2 — 触发场景 (Future Trigger) ★

1. "不知道做什么站 / 找不到下一个关键词"
2. "怎么找新词 / 蓝海词 / 有需求的词"
3. "某个新模型/新游戏/新梗火了，能不能做站？从哪找相关词"
4. "怎么从竞品/同行那里发现机会"

### 语言信号
- "找词 / 挖需求 / 新词 / 热词 / 蓝海词 / 灵感 / 找关键词 / keyword research / 选题"

### 与相邻 skill 的区分
- 与 `gefei-keyword-evaluation`：本卡负责产出**候选清单**；"这个词值不值得做"的打分与结论交给判词卡。
- 与 `gefei-intent-site-structure`：本卡找主词；围绕主词收集全部长尾并规划页面在结构卡。

## E — 可执行步骤 (Execution)

1. **定方向与市场**：明确语言/国家（默认英语、美国/全球），以及可做的页面形态（工具/游戏/信息）。
2. **按渠道各取一批**（至少 3 个渠道）：趋势上升词、词根×新事物、同行 sitemap 新 URL、竞品付费词、站找站。
   - 完成标准：候选≥20 个，每个记录来源。
3. **趋势初筛**：对每个词在 Google Trends 拉 5 年和 12 个月；记录起始时间、走势（升/平/降）、季节性；与基准词（GPTs）对比相对热度。
   - 完成标准：剔除下滑中、纯季节性已过、热度近乎 0 的词。
4. **查共识**：同义表达在趋势里加引号对比，选大家实际用的说法；查词源（它是什么、谁在搜）。
5. **SERP 快看**：搜一下，看前排是不是大站首页、是否已被完美满足（细判交给判词卡）。
6. **输出候选表**：关键词 / 来源 / 出现时间 / 走势 / 相对 GPTs 热度 / 共识表达 / 初判（进入判词 or 放弃）。

## B — 边界 (Boundary)

- 新词红利随竞争者增多而缩短，作者 2026 年也说后发者半年到一年内仍可追上（靠外链/体验），先发优势不是护城河。
- Semrush/Similarweb 对新词数据滞后，量要以谷歌趋势/Ads 关键词规划师为准。
- IP/游戏名/品牌词有版权与仿冒风险（见 onpage 卡危险网站申诉）；本卡不评估法律问题。
- 谷歌趋势找新词方法已从GitHub 社群整理内容补上（见 I 节补充）；外链列表、内部找词工具、"8 种找词方式"原文仍缺，不要假装知道。
