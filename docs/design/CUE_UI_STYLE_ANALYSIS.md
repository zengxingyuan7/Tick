# Cue（`ai.manus.agents`）UI 风格逆向拆解

> 仅用于学习界面设计，是 Tick 项目的视觉风格参考文档。证据来源：本机设备 `36f654e2` 上已安装应用，经 REA 建立清单/提取资源、aapt2 解析资源表、真机截图与 SVG 色板统计。本报告、三张关键截图与取色脚本随 Tick 项目存放于 `docs/design/`；原始 APK、提取资源与 REA 证据包留在 HiSchedule 本地 `.workbuddy/rea/cue/`（不随本项目入库）。

## 1. 目标身份与技术栈

| 项 | 值 |
|---|---|
| 显示名 / 包名 | Cue / `ai.manus.agents`（入口 `ai.manus.agents/.launcher.CueBlueGear`） |
| 版本 | `26.19.18`（versionCode 466），minSdk 26 / targetSdk 36 |
| base.apk SHA-256 | `886cc59df84feb914f07e92f613feada2d00bd201ec5b7daed70f08315c7f97f` |
| REA 清单证据 | `ev_f6c287ccb943ec811b223ae4f6b308d280626af9fa9314da733be9a5fd4e8faf`（1361 个文件，0 完整性冲突） |
| REA 提取证据 | `ev_5ca1c30a1bcb72ef9f93eb493f4679ca5db7aedbd3d3dea9913dee2709681793` |
| 技术栈 | **Flutter**（`lib/arm64-v8a/libapp.so` 43 MB AOT + `assets/flutter_assets` 769 个资源），Android 层只负责启动动画和原生桥接 |

主界面不是 Compose/XML：aapt2 资源表里只有 1 个 color 和 1 个 style，UI 由 Dart 绘制。因此 `inspect_android_package`（需 JADX）只能看到壳层，设计细节来自 Flutter 资产 + 真机截图 + AOT 资源统计。

## 2. 视觉风格一句话

**极简黑白灰的「纸感 + 大圆角胶囊 + 超大字号 + 情感化吉祥物」**：接近纯白/浅灰底、几乎无彩色、无重阴影、靠细描边与大留白建立层级，把唯一的情绪色彩交给戴皇冠的棕色小吉祥物。

### 色板（截图采样 + 475 个 SVG 统计）

| 角色 | 色值 | 来源 |
|---|---|---|
| 页面底 / 气泡底 | `#F5F5F5` | 截图采样（聊天页空白、气泡、我的页背景） |
| 卡片 / 主聊天背景 | `#FFFFFF` | 截图采样 |
| 选中态 / 次级按钮 | `#EDEDED`–`#F0F0F0` | 截图采样（底部选中胶囊、"升级"按钮） |
| 主墨色 / 图标描边 | `#0D0D0D` / `#1A1A1A` / `#34322d` | SVG 高频（279/107/74 次），`#34322d` 偏暖灰棕 |
| 次级文字 / 箭头 | `#858481` / `#8C8C8C` | SVG 高频 + 截图观感 |
| 细描边 / 分隔 | `#DADADA` / `#B9B9B7` | SVG 高频 |
| 点缀色（少量） | 蓝 `#0081F2` / `#429DFA` / `#5F9FE8`，绿 `#4CD964`，橙 `#FF815D` | SVG 统计（品牌/状态/第三方图标） |

注意：主聊天界面几乎完全不用彩色，蓝色仅出现在设置/连接应用图标与卡片小图标上。

### 字体与字号

`FontManifest.json`：`Inter` 全 9 个字重（100–900，来自 forui 包）为唯一正文字体；图标用 `ForuiLucideIcons`（Lucide 线性图标字体）+ MaterialIcons；数学公式用 KaTeX。

视觉字号明显大于常见 Android 设置页：
- 助手气泡 / 页面标题：约 24–30sp，常规或 SemiBold，行距宽松
- 设置行标题：约 20–22sp，黑色粗体
- 次级说明 / 时间分隔：约 14–16sp，中灰
- 所有文本左对齐，卡片内留白充足

### 形状与组件

- **圆角**：卡片约 32dp（大圆角矩形，接近"圆角方块"）；气泡、输入条、导航胶囊为半高胶囊；小圆形按钮（搜索、+、刷新、菜单、电话）直径约 64–72dp，1px 极浅灰描边 + 极轻阴影。
- **底部导航**：白色悬浮大胶囊（含 3 个图标）+ 右侧独立圆形按钮；选中态是浅灰椭圆底 + **实心黑色图标**，未选中是线性描边图标——用「填充 vs 描边」而非颜色表达选中。
- **气泡**：助手消息为浅灰 `#F5F5F5` 全圆角块，上下间距大，无头像、无边框。
- **侧边抽屉**：从左滑出，右侧露出原页面并带大圆角切口（类似 iOS 抽屉的"推挤 + 圆角"效果）；顶部圆形搜索/新建按钮，Agent 卡片为浅灰大圆角 + 缩略吉祥物 + 图钉；下方圆形刷新按钮；列表项为大图标 + 黑色大字 + 灰色右箭头。
- **提示卡片**：白色圆角卡 + 淡蓝小图标底 + 黑色粗体标题 + 灰色说明 + 右上关闭 ×。
- **图标**：475 个 SVG + Lucide 字体，统一 2px 圆头线性描边，黑色/深灰，少量彩色仅用于外部品牌。

### 动效与吉祥物

- `res/drawable/agent_launch_animated_icon.xml` 与 `$agent_launch_animated_icon__0..10.xml`：11 帧 APNG/AnimatedVector 风格帧，配合 `agent_launch_avatar_rise/fall/turn.xml` 做弹跳、倾斜、眨眼等弹性动效。
- `assets/flutter_assets/assets/agent_avatar_face_*.svg`：10 种表情（bashful / cheerful / curious / focused / puzzled / side_eye / skeptical / stern / wide_eyes / wink，各有深色与白色版本）+ 12 种头像形状（badge / bread / briefcase / chat / fire / heart / moon / square / star / triangle 等）。
- 顶部中央的皇冠小吉祥物 + 下方白底细描边「Cue ›」胶囊是这个产品最主要的视觉锚点：用角色表情替代彩色与装饰，承担品牌识别和情绪反馈。

## 3. 与 HiSchedule 当前规范的对照与可借鉴点

当前 HiSchedule：`docs/UI_STYLE.md` / `AppTokens.kt` 已建立 Apple HIG 连续曲率 + 玻璃材质 + 十档 `AppType` 字号 + 严格 token 化体系，更"精致/苹果化"；Cue 更"极简/大字号/去装饰"。

可借鉴（不动现有 token 体系的前提下，作为设计思路参考）：

1. **选中态用「填充 vs 描边」而非彩色**：HiSchedule 底部导航/分段控件可借鉴这种黑白对比，减少蓝色扩散。
2. **大字号 + 大留白的默认值**：Cue 的标题/气泡约 24–30sp，HiSchedule `Hero` 22sp / `Title` 17sp 在设置页里更紧凑；若做对话/提示类页面，可在现有档位内偏高取值，减少说明文字密度。
3. **卡片统一 32dp 大圆角 + 极浅灰底分层**：HiSchedule 卡片 24dp、连续曲率；对照 Cue 的 32dp 圆角 + `#F5F5F5`/`#FFFFFF` 分层，层级更靠明度而不是阴影。
4. **角色化吉祥物替代彩色装饰**：HiSchedule 目前是纯文字「Hi」图标；若想增加情感化，可考虑少量表情/状态角色，但需注意与现有极简降噪方向一致。
5. **抽屉推挤 + 圆角切口**：比全屏半透明遮罩更有层次感，可作为未来侧滑导航的参考。

不建议照搬：Cue 的整体字号对课表这种高密度信息页过大；HiSchedule 的 `uiGuard` 与 token 约束更不能为了模仿而新增随手写死的数值。

## 4. 随项目保留的文件与截图

- `screenshots/cue-home.png`（主聊天页）、`screenshots/cue-drawer.png`（侧边抽屉）、`screenshots/cue-profile.png`（我的页）
- `sample_colors.py`：PNG 像素取色脚本（如需对新的截图重新取色可直接用）

原始逆向材料（`base.apk`、分包 APK、`extracted/`、`split-extracted/lib/arm64-v8a/libapp.so`、`resources-dump.txt`、`evidence-bundle.json`）体积约 146 MB，留在 HiSchedule 本地 `.workbuddy/rea/cue/`，未随 Tick 入库。

## 5. 局限与未知

- Dart AOT 快照未被完整反编译：字号、圆角、动效曲线与颜色 token 的精确数值来自截图测量与 SVG 统计，不是 Dart 源码常量。要进一步还原 Dart 层 UI 代码，需要专门的 Flutter/Dart AOT 快照解析工具；安装 JADX 对 Flutter 应用的设计细节帮助有限（只能看 Android 壳层）。
- 截图仅覆盖主聊天、抽屉、我的三页；深色模式、设置页、Agent 详情页未逐一采样。
