# 学员内容：yuanqingsong2024/gefei-quest 2026-11-16～12-25 增量蒸馏

> **【学员内容，非哥飞原话】** 来源仓库 [yuanqingsong2024/gefei-quest](https://github.com/yuanqingsong2024/gefei-quest)。本轮处理到 commit `d98f6c42959cf5d0671f1a1a7e0c5cd3192cf0b2`（提交时间 2026-12-25 09:47，北京时间），范围为基线 `bf4e128` 之后的新增。上一轮见 `student-gefei-quest-2026-11.md`。引用时必须标注「学员内容」，不得混作哥飞原话；与哥飞冲突时以哥飞为准。
>
> 数据时效：平台规则、分成和更新时间线都是当时快照，使用前核对官方页面。

## 1. GEO / AEO checklist 增补

来源：`starters/geo-checklist/index.html`、`starters/aeo-checklist/index.html`（commit `9a43d63`，2026-11-25）。

- **被引用 ≠ 被推荐**：AI 用了你的信息却不提品牌，是被引用；点名并给出可打开的链接，是被推荐。教程和事实页适合做成易引用，工具和询价页适合做成易推荐。
- **主张要能独立成立**：关键主张写成 HTML 里能单独读懂的句子，配表格或可核查的数字与出处；同一说法最好在第三方评测或文档里也找得到。清单明确反对买文章、买榜位、买评价。
- **按具体处境分页**：用户提问常带限制、预算和用途，高价值处境单独成页或写成 FAQ。
- **前后一致**：标题、H1、首段、价格区不能矛盾。标了 Free 却要积分、登录或付费，可能被排除在推荐外。
- **对比页**：开头给要点，核心对比放表格或编号列表；标题里的年份随事实更新。清单强调这些只是便于提取，不保证被引用。
- **四层观察**：①搜索爬虫（如 OAI-SearchBot）抓过关键 URL；②用户提问时的即时抓取（如 ChatGPT-User）；③分析工具里单列的 AI 引荐；④注册或询盘记录首次来源。提及量不是成交，爬虫抓取和 llms.txt 被读都不是访问。

## 2. 官方口径摘录

来源：`data/geo-seo/2026-11-25.json`、`data/opc-briefs/2026-12-08.json`、`2026-12-12.json`，以及 `js/data.js` 的每周补给（2026-W47～W52）。以下是学员对官方文档的转述，本轮抽查了其中的状态看板、GSC 生成式 AI、llms.txt 和 Cloudflare 几条原文。

- **Google 怎么看 GEO**：为生成式 AI 搜索做优化仍是 SEO；Google 搜索本身不使用 llms.txt 这类文件。来源：[Google 生成式 AI 优化指南](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)。
- **GSC 生成式 AI 开关**：设置 → Search generative AI，所有资源默认包含；2026-08-31 起全球推出。来源：[Search Console 帮助](https://support.google.com/webmasters/answer/16908024)。
- **GSC 生成式 AI 报告**：2026-12-01 增加 AI 查询组与展示份额、点击与 CTR。2026-12-09 起 Search Analytics API 可用 `scope=generativeAi`，历史回溯到 2026-05-18，不提供平均排名和查询词明细。来源：[12-01 公告](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights)、[12-09 公告](https://developers.google.com/search/blog/2026/12/search-console-api-ai-platforms)。
- **排名更新时间线（快照）**：2026 年 11 月核心更新 11-10 开始；12 月核心更新 11-24 预告、12-02 开始、12-18 完成（开始日期是 12-16 补记的）；12 月垃圾内容更新 12-08 开始；2027 年 1 月核心更新已预告，提到时效性和更长更复杂的问题。评估时等结束后至少满一周。来源：[Google 搜索状态看板](https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history)。
- **404**：已删且无替代的页返回 404 或 410，不必逐条修；不要在 robots.txt 里拦，也不要一律跳首页。来源：[抓取错误排查](https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors)。
- **站点地图**：提交 XML 或 txt，HTML 导航页不能当站点地图提交；索引文件不能再嵌套索引；lastmod 带时间就必须带时区，只反映实质更新。来源：[站点地图文档](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)。
- **接 CDN**：冷缓存期爬取可能加重源站负担，不要一刀切拦爬虫或出验证码，吃不住时短时返回 429/503。来源：[Search Central](https://developers.google.com/search/blog/2026/11/crawling-cdn)。
- **Referer**：Google 的 Referer 只有来源域名、没有搜索词，分析数据与 GSC 对不上很常见。来源：[识别 Google 搜索流量](https://developers.google.com/search/docs/monitor-debug/identify-google-search-traffic)。
- **Cloudflare Pages**：历史部署保留 30 天，最近 100 次和当前部署除外。对外只发正式域名。来源：[Cloudflare 更新日志](https://developers.cloudflare.com/changelog/product/pages/)。
- **Product Hunt**：用注册满一周的个人账号发已上线产品，公司账号不能发；不求赞、不买赞。来源：[Product Hunt 帮助](https://help.producthunt.com/en/articles/479557-how-to-post-a-product)。

## 3. 练站小工具里的方法

- **候选词粗排**（`content/toolbox/keyword.html`）：看同地区前 10 条自然结果，(10 − 大站数) × 4 + 论坛或新站数 × 4 + 搜索量分 + 意图分。示例：2 个大站、4 个论坛或新站、月搜索 100–1000（10 分）、工具意图（12 分）得 70 分。只用于决定先研究哪个。
- **选主词**（`content/guides/choose-keyword.md`）：比较三种表达，记下日期、地区和前三结果的页型；定一个主词，留存另外两个及放弃理由。
- **意图三栏**（`js/intent-card.js`，2026-12-19）：候选词分信息型、工具型、交易型，每栏最多留 1 个，当天只主推 1 个。
- **竞品缺口三行**（`js/gap-card.js`，2026-12-03）：对照一条竞品写“已覆盖 / 没写到 / 我补上”。
- **标题与描述**（`content/cases/discount-seo.md`）：工具名在前、动作在后；描述放一组页面上真能试的输入和结果。改后记录日期，在同地区、同设备、相近时段对比。
- **上线验收**（`content/guides/check-launch.md`、`publish-static.md`、`data/public/v1/launch-checklist.json`）：手机流量和无痕窗口各开一次；title 和唯一 H1 含主词；统计里看到自己的测试访问；GSC 已验证；sitemap 已提交；有 About、Privacy 和联系方式。

## 4. Agent / Skill 变现渠道（快照）

来源：`data/agent-money/2026-11-19.json`～`2026-12-21.json`。只记类型，不背书收益。

- 第三方货架：MCP 订阅（如 MCPize）、Actor 市场（Apify Store）、Skill 商店。
- 云市场：AWS、Microsoft、Google Cloud Marketplace，留意收款地区限制。
- 国内按次收款：支付宝 SkillPay、Machine Pay 等。
- 按次向 Agent 收费的协议类方案：Stripe MPP、Cloudflare paidTool，部分仍属实验性。
- 变化很快：一个多月里就出现平台停服、更名。上架前核对官方条款、地区和结算方式。

## 本轮未展开

- ai-wool、github-finds、money-rank、rank-history 日更快照，旧 daily-packs 的零星修订和 ai-life 选题：时效短或属选题记录。
- opc-briefs 中面向国内平台的开号与接单条目、闲鱼执行包：与出海建站关系不大。
- 站点改版方案、前端与构建脚本：工程维护。
