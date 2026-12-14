# Design Skills · 软件设计技能

[中文](README.md) · [English](README.en.md)

面向支持 [Agent Skills](https://agentskills.io/specification) 的工具，用于构思、构建和评议软件界面。按要交付的工作选择技能，每个目录都能独立使用。

**当前工作树包含七项技能，尚未发布。** [已发布的 v0.2.0](https://github.com/Ethan-decoy/design-skills/releases/tag/v0.2.0) 包含视觉设计、交互设计和数据可视化三个原有入口。要试用重构内容，请使用当前源码。

## 按需要解决的问题选择

先看用户要决定什么，再看需要什么证据。即使界面上同时有图表、颜色和控件，也只处理与委托有关的部分。两项工作都需要各自的结果时再组合技能。

| 委托 | 哪个技能负责 | 怎样判断完成了 |
| --- | --- | --- |
| 为产品建立或改变视觉语言 | [art-direction · 艺术指导](art-direction/SKILL.md) | 关键画面能表达预期感受，还说得清换内容时什么保留、什么改变 |
| 把内容做成具体页面与组件 | [visual-design · 视觉设计](visual-design/SKILL.md) | 真实尺寸下读得出主次和归属，换屏、换字后仍成立 |
| 专门决定颜色怎样搭配和分工 | [color-design · 界面配色](color-design/SKILL.md) | 有实际底色上的配色依据，相关主题与状态组合经得起核验 |
| 组织入口，决定操作后系统怎样响应 | [interaction-design · 交互设计](interaction-design/SKILL.md) | 能走通路径，知道每步作用于谁、怎样反馈、如何恢复 |
| 决定数据怎样表达和比较 | [data-visualization · 数据可视化](data-visualization/SKILL.md) | 能说明是否需要图形，读数、尺度、图例与统计口径一致 |
| 判断已有作品的审美得失或选稿 | [design-critique · 设计讲评](design-critique/SKILL.md) | 能在作品中指出支持或削弱判断的细节，说明保留什么和改动代价 |
| 判断人在哪里容易出错，验证实际表现或感受 | [human-factors · 人因工程与用户验证](human-factors/SKILL.md) | 区分观察与假设，有对应人群、任务、反馈或验证办法 |

## 同一个问题，何时换技能

- **「哪版更好？」** 在一次创作里探索方向并选稿属于艺术指导。单独比较已有作品属于设计讲评。想知道目标人群怎么选，需要向他们求证。修正选定稿的断行只需视觉设计。
- **「颜色不对。」** 色块代表什么数值，归数据可视化。底色不变、核对字能否读清，归界面配色。排页面时顺带使用现成颜色，归视觉设计。
- **「找不到入口。」** 分类名称难懂，检查交互设计。窄屏把入口挤走，检查视觉设计。要查明新手实际走错哪一步，做用户验证。

每项技能都能自查本职工作。只要意见就保留原件，要求改动时再按范围实施。证据不足以区分原因时，先核对最能改变判断的一份材料，例如同一页的宽屏和窄屏截图。

## 单独使用与组合

可以点名技能。支持自动选择的工具也可以[根据名称和描述加载](https://agentskills.io/home#how-do-agent-skills-work)，实际调用取决于客户端和当前任务。下面每行都是独立委托。

```text
这款试字工具像套了模板。用字形本身做出两种美术方向，先给我看局部试排。
从专业审美角度评评这两版试字工具，给独立出版人用你选哪个？先别改。
沿用选定的方向做出试字页，看看手机上换成更长的句子会怎样。
给校样台做深浅主题，订单同时被选中又有异常时，两种状态都要认得出。
交接班老是漏看结果待确认的订单。分析原因，设计一个验证改法的任务。
请用 data-visualization 检查这张月报的分母和断采标注，只给审查意见。
```

- **新产品**需要探索方向并做成页面时，可以组合艺术指导与视觉设计。沿用既有风格修断行，只需视觉设计。
- **工作台**需要同时设计布局和操作时，可以组合视觉与交互设计。图表原样保留时，调整周边面板无需重做图表。专门核对数据表达时再用数据可视化。
- **沿用旧调用**时，三个原名仍有效。以前用 `visual-design` 做整体审美讲评的用户可改用 `design-critique`。若只安装原有入口，仍可直接要求在该范围内检查和改进。

## 安装与语言

从源码选择需要的完整技能目录，导入工具或复制到其扫描位置。保留同目录中的 `references/`。支持 `.agents/skills/` 约定的工具可使用用户目录下的 `~/.agents/skills/` 或项目中的 `.agents/skills/`。更新已有安装前留意本地修改。无需安装仓库根目录、`evals/` 或 `research/`。[客户端发现机制](https://agentskills.io/client-implementation/adding-skills-support#where-to-scan)

中文 `SKILL.md` 是每个目录的唯一标准入口。`SKILL.en.md` 是英文译文，专业参考以中文按需读取，`agents/` 提供可选界面元数据。技能之间没有强制依赖。

### 已发布版本

| v0.2.0 | 安装包 | 版本源码 |
| --- | --- | --- |
| `visual-design` | [下载 ZIP](https://github.com/Ethan-decoy/design-skills/releases/download/v0.2.0/visual-design-v0.2.0.zip) | [v0.2.0](https://github.com/Ethan-decoy/design-skills/tree/v0.2.0/visual-design) |
| `interaction-design` | [下载 ZIP](https://github.com/Ethan-decoy/design-skills/releases/download/v0.2.0/interaction-design-v0.2.0.zip) | [v0.2.0](https://github.com/Ethan-decoy/design-skills/tree/v0.2.0/interaction-design) |
| `data-visualization` | [下载 ZIP](https://github.com/Ethan-decoy/design-skills/releases/download/v0.2.0/data-visualization-v0.2.0.zip) | [v0.2.0](https://github.com/Ethan-decoy/design-skills/tree/v0.2.0/data-visualization) |

旧版校验值见[发布页](https://github.com/Ethan-decoy/design-skills/releases/tag/v0.2.0)的 `SHA256SUMS.txt`。

## 验证与反馈

[验证说明与用例](evals/README.md)分别检查技能选择、未点名的真实调用和成品表现。[视觉设计研究笔记](research/visual-design.md)说明怎样把产品气质落实到画面。

欢迎反馈使用场景、实际加载的技能和产物表现。[提交反馈](https://github.com/Ethan-decoy/design-skills/issues)
