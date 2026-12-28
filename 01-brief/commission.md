# B1-00182 — 潮汐学苑 / Tide Academy
原创模拟委托 · 难度：困难 / Original fictional commission · Hard
作品和输入均为针对本单独立编写的合成材料，不冒充真实客户、员工或人工测试。
All materials are original synthetic assets for this commission; no real learner information.

## 需求 / Commission
社区学习工作室希望把零散的入门课程整合为一个清晰、无须登录的个人学习空间。交付一个在本地直接打开即可运行的网页平台，不接服务器、不收集个人信息。以 02-input 为独立资料包。用户先从 12 门课程、3 个类别中发现课程，使用中英双语界面，进入学习页；每门课程 4 节课，五题独立测验。必须支持中途离开、继续下一未完成课程和重新学习。
A community learning studio needs a local-first web learning space: discover 12 courses across 3 categories, bookmark, study four lessons per course, complete a five-question quiz, and resume work offline. No login, network, payment or real-world credentials.

### 必达需求 / Required
R01: 首页与课程库：搜索中英文标题及描述，类别与进度筛选可组合；显示结果数、无结果及清除筛选；收藏开关即时更新，可只看收藏。 / Combined title/description search, category and status filters, empty state, clear, bookmark filter.
R02: 12 门不同课程、三个类别，每门 4 节实际内容，展示时长、难度、进度、下一节；首页统计整体完成节数（总计48）、达标课程、收藏数。 / 12 courses, 3 categories, 4 substantive lessons each, 48 overall; durations, levels and progress.
R03: 学习工作区含课程说明、顺序课程清单、内容及完成按钮；完成操作幂等，允许重新阅读；继续学习定位到首个未完成章节。 / Read and mark lessons once, resume first unfinished lesson.
R04: 每课五题四选一；所有五题选择后才可交卷，分数为正确数 / 5；支持重试、反馈正确答案；保留最佳成绩。 / Five four-choice questions; no premature submission; score correct/5, feedback, retry, best retained.
R05: 只有该课程 4/4 节完成且最佳分至少 4/5 时解锁本地学习证书，明确不是认证凭据。 / Mock certificate unlocks only at 4/4 and best score ≥4/5.
R06: 本地持久化记录收藏、完成节、最佳分与界面语言。提供确认对话框清空全部学习记录，取消不改变数据。 / localStorage persistence and confirmed reset; cancel keeps data.
R07: 可使用中文与英文，切换即时生效并保留进度；320/390 和1440宽均可用，无全页横向滚动；键盘焦点可见、按钮语义、表单标签、减少动效。 / Bilingual, responsive, keyboard-operable, reduced motion.
R08: 原始输入、参考代码、明确二元 rubric、权利来源、真实测试命令与实际证据；无外部资源或依赖。 / Complete package, no external assets/dependencies, reproducible evidence.

非范围 / Out of scope: 用户认证、教师后台、课程购买、真实证书、云端同步、视频流及支付。无需真实身份或真实数据。
