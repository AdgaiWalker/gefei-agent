# 更新记录

## 2026-12-29（公众号 39 篇增量 + 学员仓增量）
- 新增 39 篇公众号文章：2026-11-09～12-24 的 35 篇，加上此前漏收的 20261102、20261103、20261104、20261107 共 4 篇；总数 867 → 906 篇，截止 2026-12-24。
- 13 张能力卡（含 7 个独立 Skill）各加「公众号补充」小节：哥飞本人方法与案例 55 条，嘉宾/群友/转载稿 38 条。后者逐条标注发言人，不作为哥飞原话。
- gsc-diagnosis：GSC 两个信号——首页曝光出现未覆盖的词就另上内页；已编入索引缩、未编入涨就停手（20261201）
- backlinks-promotion：付费 AI 导航站用 utm 单独算账及最新价格（20261212）；按竞争度分三档做外链（20261203）
- onpage-launch：用搜索模拟器对比前排网页（20261113）；有搜索流量的页面只微调（20261201）
- keyword-discovery / keyword-evaluation：固定新词信源，新词先做、老词先看变现（20261203）；嘉宾 Sunday 的找词循环与三维打分（20261223）
- competitor-research：三步快估广告收入（20261209）；嘉宾 Sunday 看站盯异常（20261223）
- chatgpt-traffic：嘉宾大罗的 GEO 五步实操（20261224）；转载稿中“被引用不等于被推荐”（20261119）
- intent-site-structure：学维基百科搭详情页与分类页（20261103）；用户生成页放子域名（20261107）
- programmatic-pages / multilingual：先做好工具页再小批铺页（20261211、20261201）；每种语言单独找词（20261122）
- first-site-roadmap / site-portfolio：建站引擎思路与 GeFeiSites 信息（20261115、20261122）；嘉宾「不晚」、生姜 Iris 的起步与站群经验（20261207、20261222）
- monetization-pricing：从定价页读卖点（20261203）；群友 Wu 按次收费（20261109）；嘉宾「不晚」漏斗下钻（20261207）与生姜 Iris 转化参考线（20261222）
- 新增【学员内容】[yuanqingsong2024/gefei-quest 2026-11-16～12-25 蒸馏](gefei/references/practitioner/student-gefei-quest-2026-12.md)（yuanqingsong2024/gefei-quest，bf4e128..d98f6c4，2026-12-25）：GEO 清单增补、官方口径摘录、练站小工具方法、Agent 变现渠道快照。7 条短引进 chatgpt-traffic、competitor-research、gsc-diagnosis、keyword-evaluation、onpage-launch。
- 同步路由入口、overview、cheatsheet 与独立 Skill 的篇数，重算 `BUILD_MANIFEST.json` 哈希。

## 2026-12-07（仓库自动化校验与清单对齐）

- 新增零依赖校验脚本 [scripts/verify_repo.py](scripts/verify_repo.py) 及 GitHub Actions 工作流 [.github/workflows/ci.yml](.github/workflows/ci.yml)，自动校验 JSON 合法性、`BUILD_MANIFEST.json` 与 `capability-destinations.json` 覆盖及 SHA-256 哈希一致、全部 `gefei*/SKILL.md` frontmatter、内部 Markdown 链接与锚点、`sources/articles-index.md` 篇数，以及本地绝对路径泄露。
- 修复清单与元数据漂移：`BUILD_MANIFEST.json` 的 `published_hashes` 补全此前遗漏的 2 张路由能力卡（`gefei-chatgpt-traffic.md`、`gefei-competitor-research.md`），覆盖全部 13 张能力卡与 8 个入口；同步 7 个独立 `gefei-*/SKILL.md` 的 `cangjie.source-title` 与 `gefei/references/cheatsheet.md` 标题中的篇数（`862篇` → `867篇`），并重算对应 SHA-256 哈希。
- 同步 [README.md](README.md) 公开仓库来源表（补齐 `qiayue/OpenGeFei` 与 `gangbo/gefei-make-money`，与 [SOURCES.md](SOURCES.md) 一致），并在「许可证」小节说明 `LICENSE` 保持 `CC BY-NC 4.0`（SPDX `CC-BY-NC-4.0`）原意以及 GitHub 显示 `Other` / `NOASSERTION` 的原因。

## 2026-11-17（新增本队执行规则）

- 新增 [本队判词执行规则](gefei/references/practitioner/team-keyword-rules-2026-11-17.md)（**工程约束，非哥飞原话**）：本队 2026-11-10 流水线试跑后自定的 5 条兜底——阈值不凑数（做≥70/不做≤50，不够照实发）、数据缺失不给满分（SERP 空时「供」「强」标无数据、总分封顶）、文案不许含糊（有 Suggest 写「无 Trends 数值」）、同名干扰最多算观察并给收窄词、打分来源必须披露且判分标准公开。
- 性质与边界：前四条对应判词卡已有口径（三分结论、意图一致性），属落地兜底；第五条（来源披露与标准公开）是本队新增，哥飞原文未涉及。与哥飞原话冲突时以哥飞为准。
- 同步 README（来源清单第 6 条）、SOURCES（新增第 6 节，原校验节改为第 7 节）。判词卡与路由卡未改动，`BUILD_MANIFEST.json` 的 `published_hashes` 保持原样（新文件不在已登记清单内）。

## 2026-11-16（同步学员内容）
- 新增两份【学员内容】蒸馏（非哥飞原话）：[gangbo/gefei-make-money 2026-11](gefei/references/practitioner/student-gangbo-2026-11.md)（commit 4a9859f：网页休闲游戏调研、游戏开发 AI Skill/MCP、Ren'Py 网页体积与嵌入、Agent 替代测试）、[yuanqingsong2024/gefei-quest 2026-11-10～16](gefei/references/practitioner/student-gefei-quest-2026-11.md)（commit bf4e128：GEO/AEO checklist 与日更快照要点）。
- 短引至找新词卡、建站上线卡、变现定价卡、意图结构卡（独立卡+路由副本），以及 ChatGPT 流量路由卡。每条保留「学员内容」标注和来源仓库 / commit。
- 自本日起，标注为「学员内容」的蒸馏默认同步到本仓库；原文标注"不要外传"或付费会员专属的内容、密钥和个人信息仍不同步。同步 SOURCES、README、CHANGELOG。


## 2026-11-09（公开 OpenGeFei 补充）
- 同步哥飞本人仓库 [qiayue/OpenGeFei](https://github.com/qiayue/OpenGeFei)（commit 4b9243a）的补充：7 张独立卡和 13 张路由卡加「哥飞本人仓库补充」节（2026-10-27 整理，与旧内容冲突时以该节为准），总路由 gefei/SKILL.md 加「一手来源」说明。
- SOURCES 的 GitHub 来源表加 OpenGeFei 一行并记下许可：无 LICENSE 文件；README 写明版权归哥飞、欢迎转发分享、转载单篇需注明出处并附原文链接。

## 2026-11-09（补齐落后部分）
- 补入 11-02 那次增量：公众号 20261029《新站外链还要不要买？先在GSC里对比24小时和28天》——GSC 诊断卡（独立卡+路由副本）补「24 小时追上 28 天」起量信号、看 3 个月曲线、以 GSC 为准不等 Ahrefs、继续/停止发外链的判断规则；外链卡补老词大词先算账定预算（立场细化：从“一般不算 ROI”到“老词大词可按回报算预算”）、付费外链约 50 多天见效、曝光掉了先查体验。
- SOURCES 蒸馏基线更新到 20261108；文章索引补 5 篇（20261029、20261101、20261106×2、20261108），共 867 篇。20261101 社群涨价公告不进能力卡。

## 2026-11-09
- 公众号 20261106《设了 Canonical，谷歌还是收录了复制站》：建站上线卡补“复制站抢排名、Canonical 拦不住、多余域名 301”；GSC 诊断卡补复制站收录检查三步；变现定价卡补“新站先别急变现，用自己域名申请 AdSense”。
- 公众号 20261106 上海 AI 出海峰会（只取哥飞本人分享）：ChatGPT 流量卡补群友悬赏数据、9-28 新站案例、实操清单；变现定价卡补按流量来源（ChatGPT/谷歌/必应）定价；找新词卡补“新词源头在社媒，谷歌趋势晚几天”。
- 公众号 20261108《花了1.7万美元买外链，没把老站救回来》：外链卡、站群卡标【立场变化】——跌下来长期横盘的 2024 年老站不再砸外链挽救，预算改投新域名新站；GSC 诊断卡补“外链与流量放一张图”的判断法。
- 新增 GitHub 来源 [gangbo/gefei-make-money](https://github.com/gangbo/gefei-make-money)：外链卡补哥飞对 Product Hunt、TAAFT、Toolify、Creati.ai 的评论，导航站价格与旧记录不同，标【信息变化】；找新词卡补哥飞 SEO 工具箱（标「非哥飞原话/学员整理」）。

## 2026-10-28
- 按读者 [@yikun900655](https://x.com/yikun900655/status/2115263205782299124) 反馈和考卷自查修三处（不改原意、不加能力）：判词卡「回报」加使用提醒（先问谁会付钱，举 2025-02-09 日 5K 零付费案例，指向变现定价卡）；外链卡纠正 PR 与 SERP 合作的先后（2026-08-17 原文：两条路不必固定顺序）；变现定价卡补 Google Ads 500 元案例的原因与解法（2025-04-07）。
- 新增「哆啦的笔记」来源：公开 [西门出海经验，哆啦 2026-10-27 整理](gefei/references/practitioner/ximen-2026-10-27.md)（个人笔记，非哥飞原话；已删去含第三方人名与联系方式的待办一节），路由卡、SOURCES、README 同步引用。
- 能力卡引用的 GitHub 来源补上原文发布日期（148 处）。
- 判词、找新词、变现定价、竞品研究四张卡加「数据时效规则」：方法照用，搜索量/竞争度/价格/收入等数字下结论前重查，以新数据为准。采纳读者 [@growaiskills](https://x.com/growaiskills/status/2115111506060701768) 的建议。
