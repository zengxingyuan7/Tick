# Tick · 初始预期计划

> 版本：v0.1（初始草案） · 日期：2026-12-30
> 状态：**已定** = 项目身份、技术基座、视觉风格基线、三 Tab 结构、教务能力来源；**待定** = 功能页具体纳入哪些功能、本地存储选型、品牌资产等，将在后续会话中逐项确认后补齐。

---

## 1. 项目定位

Tick 是一个**独立于 HiSchedule** 的全新 Android 课表应用，用 Flutter 实现，视觉上模仿 Cue（`ai.manus.agents`）的极简黑白灰风格。

| 项 | 定名 / 值 |
|---|---|
| 应用名 | Tick（中文可选「课刻」） |
| 项目目录 | `C:\Users\user\StudioProjects\Tick` |
| Application ID / namespace | `com.hayes.tick`（与 `com.hischedule.app` 不同，可双开共存） |
| pubspec name | `tick` |
| 平台 | 仅 Android |
| 框架 | Flutter 3.50.4 / Dart 3.14.4 |
| SDK 基线 | `minSdk 24`（Android 7.0，覆盖约 99% 活跃设备）、`targetSdk / compileSdk 36`（Android 16） |
| 签名 | 独立 keystore `tick.jks`，`keyAlias = tick`，与 HiSchedule 互不覆盖 |
| 版本起点 | `1.0.0+1`（versionCode 1，与 HiSchedule 的 47 无关） |

**与 HiSchedule 的关系**：完全独立的新仓库、新包名、新数据空间；HiSchedule 的 Kotlin/JVM 代码（Jsoup 教务抓取、Room、DataStore、Glance 小组件）不复用。教务功能以随项目存放的 [docs/GDJWC_API_MAP.md](docs/GDJWC_API_MAP.md) 为接口依据，在 Dart 侧从零重新实现（详见 §6.2、§6.3）。

---

## 2. 技术基座：ForUI

**决定：使用开源组件库 [ForUI](https://github.com/duobaseio/forui) 作为 UI 基座，不从头手绘组件。**

选择依据：

1. **同源**：逆向 Cue 的 `FontManifest.json` 显示其字体栈来自 `forui`（Inter 全 9 字重 + `ForuiLucideIcons`），也就是说 Cue 本身大概率就基于 ForUI。用同一套库，视觉基因天然一致。
2. **风格吻合**：ForUI 是 shadcn/ui 风格的极简黑白灰 Flutter 组件库，提供 `FTheme` / `FColors` / `FTypography` / `FStyle` 主题体系，可精确覆盖色板、圆角、字号。
3. **版本匹配**：`0.28.1`（2026-12-04，MIT，约 2.5k★）要求 Flutter 3.50.0+，Tick 的 3.50.4 正好满足。
4. **组件齐全**：Card、Tile/TileGroup、BottomNavigationBar、Sidebar、Sheet/PersistentSheet、Dialog/Alert、Calendar 等 50+ 组件，覆盖 Cue 的胶囊导航、推挤抽屉、大圆角卡片、设置行、提示卡。
5. **可渐进接入**：提供 `toApproximateMaterialTheme()`，必要时可与 Material/Flutter 原生组件混用，不必全盘替换。

接入方式（待正式实施）：

```powershell
cd C:\Users\user\StudioProjects\Tick
flutter pub add forui
```

```dart
FTheme(data: FTheme.neutral.light.touch, child: const FScaffold(child: ...))
```

再通过 [Forui Create](https://create.forui.dev) 可视化调色与圆角，导出 `FThemeData` 固化到 `lib/design/theme.dart`。

---

## 3. 视觉风格目标：模仿 Cue

一句话概括：**极简黑白灰的「纸感 + 大圆角胶囊 + 大字号 + 大量留白」**，几乎不用彩色、不靠重阴影，靠明度分层与细描边建立层级。

### 3.1 色板基线（来自 Cue 真机截图采样与 475 个 SVG 统计）

| 角色 | 色值 | 用途 |
|---|---|---|
| 页面底 / 次级块 | `#F5F5F5` | 页面背景、浅灰气泡、抽屉卡片 |
| 主卡片 / 悬浮层 | `#FFFFFF` | 卡片、底部胶囊导航 |
| 选中态 / 次级按钮 | `#EDEDED` – `#F0F0F0` | 选中胶囊底、次级操作按钮 |
| 主墨色 | `#0D0D0D` / `#1A1A1A` / `#34322d` | 标题、正文、实心图标（`#34322d` 偏暖灰棕） |
| 次级文字 / 箭头 | `#858481` / `#8C8C8C` | 说明文字、时间、右箭头 |
| 细描边 / 分隔 | `#DADADA` / `#B9B9B7` | 圆形按钮描边、分隔线 |
| 点缀色 | 蓝 `#0081F2` / `#429DFA` 等 | 仅用于极少量状态/外链，不扩散到导航 |

### 3.2 字体与图标

- 正文：**Inter**（ForUI 自带，全字重 100–900）
- 图标：**Lucide** 线性图标（`ForuiLucideIcons`），统一 2px 圆头描边
- 字号：明显大于常规 Android 设置页；标题/气泡约 24–30sp，设置行约 20–22sp，次级说明约 14–16sp；具体档位在 `lib/design/tokens.dart` 中固化，页面不得散落硬编码数值

### 3.3 形状与交互

- **圆角**：卡片约 32dp 大圆角；气泡、输入条、底部导航为半高胶囊；圆形图标按钮直径约 64–72dp + 1px 极浅描边
- **选中态**：浅灰椭圆底 + **实心黑图标**（未选中为线性描边图标），用「填充 vs 描边」而非颜色区分
- **侧边抽屉**：从左推挤滑出，右侧露出原页面并带大圆角切口，而非全屏半透明遮罩
- **无重阴影**：层级靠 `#F5F5F5` / `#FFFFFF` / `#EDEDED` 明度差与细描边

### 3.4 风格适用边界（核心矛盾：极简大字号 vs 课表高密度）

| 范围 | 策略 |
|---|---|
| 启动/欢迎、侧边抽屉、底部胶囊导航、设置/关于、空状态、提示卡、登录页 | **直接照搬 Cue 风格** |
| 周课表网格、课程/考试/成绩列表 | **做密度适配**：沿用色板、圆角与填充/描边规则，但字号与间距为高密度网格单独设档，不照搬 24–30sp |

### 3.5 情感化元素（可选，待定）

Cue 用戴皇冠的棕色小吉祥物 + 10 种表情 SVG 承担品牌识别与情绪反馈。Tick 是否做同类角色、角色形象与名称，**待后续确认**；若做，需提前统一资源前缀（如 `tick_avatar_*.svg`）。

---

## 4. 工程结构与约定

```text
Tick/
├── PLAN.md                       # 本文件，初始预期计划
├── docs/
│   ├── GDJWC_API_MAP.md          # 教务接口地图（脱敏版，功能实现依据）
│   └── design/                   # Cue 风格参考报告、真机截图与取色脚本
├── android/                      # 仅 Android 平台
├── lib/
│   ├── main.dart
│   ├── design/                   # 第一优先级：设计系统
│   │   ├── tokens.dart           # Cue 色板、32dp 圆角、胶囊、字号档位、间距
│   │   ├── theme.dart            # 基于 ForUI 的 TickTheme（先只做浅色）
│   │   └── components/           # 胶囊导航、圆形按钮、大圆角卡片、设置行、提示卡、推挤抽屉
│   ├── domain/                   # 课程、学期、周次等模型
│   ├── data/                     # 教务抓取、本地库、设置
│   └── ui/                       # 页面
├── test/                         # flutter test 守卫测试 + 解析单测
└── pubspec.yaml                  # name: tick
```

约定：

- **先设计系统，后业务**：第一阶段的产出是 token + 组件 + 三张样屏，真机验证「Cue 风格套在课表上是否成立」，成立后再铺业务。
- **样式守卫**：仿照 HiSchedule 的 `uiGuard`，用 `flutter test` 约束页面不得硬编码色值、圆角、字号，只允许引用 `design/tokens.dart`。
- **先只做浅色**：Cue 深色模式未采样，不凭空编造，后续有需要再单独设计。
- **字号与无障碍**：从一开始就考虑 Dynamic Type / 系统字体缩放与 TalkBack 语义。
- **构建环境**：本机 `JAVA_HOME` 指向不存在的 jdk-17，命令行构建需前缀 `JAVA_HOME="/d/Program Files/Java/jdk-25.0.5.1"`；Android Studio 内构建用自带 JBR 更稳。
- **发版习惯**：沿用既有约定——发布新版本前先给用户看更新日志并确认，Release 标题统一为纯 `vX.Y.Z`。

---

## 5. 阶段里程碑

| 阶段 | 目标 | 产出 |
|---|---|---|
| **0 · 基座（已完成）** | 项目创建、包名与 SDK 基线固定、Debug 构建跑通 | `Tick/`、`com.hayes.tick`、`minSdk 24 / targetSdk 36`、`app-debug.apk` |
| **1 · 设计系统** | 接入 ForUI，固化 Cue 配色的 `FThemeData` 与 `tokens.dart`，搭组件骨架与样式守卫 | `lib/design/`、`test/design_guard_test.dart` |
| **2 · 样屏验证** | 按三 Tab 画「周课表 + 功能 + 我的」三张样屏，真机装机看密度与字号是否成立 | 三张样屏 + 真机截图评估 |
| **3 · 业务闭环** | 按三 Tab 结构实现首版：课表页、功能页、我的页；教务能力按接口地图在 Dart 侧重新实现（具体功能范围见 §6.2） | 待定 |
| **4 · 扩展** | 小组件、成绩/考试、通知、更新检查等 | 待定 |

---

## 6. Tab 栏与功能范围

### 6.1 Tab 栏结构 · 已定

三个 Tab，按 Cue 风格做成**白色悬浮胶囊导航**，选中态用「浅灰椭圆底 + 实心黑图标」、未选中用线性描边图标，不靠颜色区分：

| 顺序 | Tab 名称 | 职责 |
|---|---|---|
| 1 | **课表** | 首屏，周课表视图、周次切换、课程详情；应用打开即落在这里 |
| 2 | **功能** | 各种教务功能的聚合入口页，按功能项进入各自的查询/操作页 |
| 3 | **我的** | 账号与个人信息、设置、关于（含应用信息与更新入口，若后续做） |

- 侧边抽屉与底部 Tab 栏的分工、以及是否保留 Cue 那种右侧独立圆形按钮，**待样屏阶段确认**；不为了形式感增加第四个元素。
- 课表页是高密度网格，按 §3.4 做密度适配；功能页与我的页可更贴近 Cue 的大字号与留白。

### 6.2 功能项目清单 · 来源已定，条目待确认

**原则（已定）**：第二页「功能」里的每一项，都**以项目内的 [docs/GDJWC_API_MAP.md](docs/GDJWC_API_MAP.md)（广东海洋大学正方教务系统 WebVPN 接口地图，脱敏版）为唯一能力来源，在 Dart 侧自己重新实现**——不复用旧项目的 Kotlin/JVM 代码，也不直接搬运旧 App 的界面。接口地图是语言无关的说明文档，可完整继承。

接口地图提供的候选能力池（按菜单总表与已实测查询 XHR 归纳，供后续勾选）：

| 类别 | 候选功能 | 菜单码 / 依据 |
|---|---|---|
| 课表相关 | 个人课表、按周次课表、班级课表、辅修二学位课表 | N2151 / N2154 / N214505 / N214555 |
| 成绩 | 学生成绩查询、历年成绩排名、平均学分绩点排名、成绩总表 | N305005 / N309110 / N309106 / N558020 |
| 考试 | 考试信息查询 | N358105 |
| 教室 | 查询空闲教室 | N2155 |
| 学业 | 学生学业情况、学籍预警、毕业审核、教学日历、教学执行计划 | N105515 / N105505 / N105508 / N155015 / N153540 |
| 选课与报名 | 自主选课、课程预选、筛除结果、重修报名、辅修报名、缓考补修退选报名、创新分申请、课程替代 | N253512 / N253525 / N253513 / N1056 / N1053 / N2511 / N4755 / N151530 等 |
| 个人信息 | 查询个人信息、个人信息维护、学生选课学分及退课情况 | N100801 / N100808 / N255076 |

> 具体首版纳入哪几项、哪些放二期、哪些不做，**待后续确认**；不建议一次把 39 个菜单全搬进来。

### 6.3 教务接入与数据层 · 原则已定，选型待定

- **从零实现**：按 `docs/GDJWC_API_MAP.md` §1 的 WebVPN 地址、登录与会话约定、页面打开约定、请求/响应格式，以及 §3 的通用查询骨架（`gnmkdm` 菜单码、页面外壳、页面脚本、POST 查询、`Referer` 头），在 Flutter 侧用 Dart 的 HTTP + HTML 解析库自行实现抓取与解析，并为解析逻辑写纯 Dart 单测。
- **与旧项目的关系**：`docs/GDJWC_API_MAP.md` 只作接口参考；旧项目的 Jsoup / Room / DataStore / Glance 实现不迁移。
- **待定**：本地存储方案（Drift / Isar / shared_preferences 等）、凭证与会话持久化方式、缓存与离线策略。

---

## 7. 待定事项（后续会话逐项确认）

> 以下条目**故意留空**，等用户给出预期后再写入，不预先替用户拍板。

### 7.1 功能页具体功能清单 · TBD

- [ ] 首版必备功能（从 §6.2 候选池中勾选）
- [ ] 二期功能
- [ ] 明确排除的功能

### 7.2 导航细节 · TBD

- [ ] 侧边抽屉与 Tab 栏的分工
- [ ] 是否保留独立圆形按钮及其职责

### 7.3 数据层选型 · TBD

- [ ] 本地存储方案
- [ ] 登录与凭证管理、缓存与离线策略

### 7.4 品牌与发布 · TBD

- [ ] 应用图标、吉祥物（是否做、叫什么）
- [ ] 中文显示名是否启用（「课刻」）
- [ ] 更新检查与发布渠道

---

## 8. 参考材料

随本项目存放（转文件夹即可直接查看）：

- 本计划：[PLAN.md](PLAN.md)
- 教务接口地图：[docs/GDJWC_API_MAP.md](docs/GDJWC_API_MAP.md)（脱敏版，功能实现依据，见 §6.2）
- Cue 风格逆向报告：[docs/design/CUE_UI_STYLE_ANALYSIS.md](docs/design/CUE_UI_STYLE_ANALYSIS.md)，配套真机截图 `docs/design/screenshots/` 与取色脚本 `docs/design/sample_colors.py`

外部参考：

- ForUI 仓库：https://github.com/duobaseio/forui ，文档：https://forui.dev/
- ForUI 主题生成器：https://create.forui.dev
