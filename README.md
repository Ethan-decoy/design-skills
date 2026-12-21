# Design Skills · 软件设计技能

面向支持 [Agent Skills](https://agentskills.io/specification) 的工具，用于构思、构建和评议软件界面。按要交付的工作选择技能，每个目录都能独立使用。

**可以只说想做什么。** 例如「帮我做个记录自己看过的展览的小程序，先给我看首页」。还没定风格时，可以从看展经历和手头的材料里找构思，直接做成看得见的页面。已有一套风格时，就按现有约定把新内容排好。

**当前工作树包含六项技能，尚未发布。** 原 `art-direction` 的视觉构思、素材指导和风格延展已并入 `visual-design`。[已发布的 v0.2.0](https://github.com/Ethan-decoy/design-skills/releases/tag/v0.2.0) 包含视觉设计、交互设计和数据可视化三个原有入口。要试用重构内容，请使用当前源码。

## 按需要解决的问题选择

先看这次还需要决定、实现或核验什么。画一张选中后的静态稿，可以沿用现成的点击规则。让选择真正生效、处理迟到的结果，就要完成交互设计。同一份委托包含几项独立工作时，可以组合相应技能。[六项技能的职责边界](research/design-skills-architecture.md#六项技能的职责边界)

| 委托 | 哪个技能负责 | 怎样判断完成了 |
| --- | --- | --- |
| 构思界面风格、指导图像创作、设计或改进页面与组件 | [visual-design · 视觉设计](visual-design/SKILL.md) | 构思足以指导选材和试排。做成界面时，能看出主次与归属，换内容后仍保住关键关系 |
| 专门决定颜色怎样搭配和分工 | [color-design · 界面配色](color-design/SKILL.md) | 有实际底色上的配色依据，相关主题与状态组合经得起核验 |
| 组织入口，决定操作后系统怎样响应 | [interaction-design · 交互设计](interaction-design/SKILL.md) | 能走通路径，知道每步作用于谁、怎样反馈、如何恢复 |
| 决定数据怎样表达和比较 | [data-visualization · 数据可视化](data-visualization/SKILL.md) | 能说明是否需要图形，读数、尺度、图例与统计口径一致 |
| 判断已有作品的审美得失或选稿 | [design-critique · 设计讲评](design-critique/SKILL.md) | 能在作品中指出支持或削弱判断的细节，说明保留什么和改动代价 |
| 判断人在哪里容易出错，验证实际表现或感受 | [human-factors · 人因工程与用户验证](human-factors/SKILL.md) | 区分观察与假设，有对应人群、任务、反馈或验证办法 |

## 同一个问题，何时换技能

- **「哪版更好？」** 创作中试排选稿、继续指导摄影师补拍，归视觉设计。单独评价已有作品归设计讲评，哪怕是自己先前做的稿。要知道目标人群怎么选，需要向他们求证。
- **「颜色不对。」** 色块代表什么数值，归数据可视化。底色不变、核对字能否读清，归界面配色。排页面时顺带使用现成颜色，归视觉设计。
- **「找不到入口。」** 分类名称难懂，检查交互设计。窄屏把入口挤走，检查视觉设计。要查明新手实际走错哪一步，做用户验证。
- **「焦点和选中混在一起。」** 画出两种标记的区别，归视觉设计。核验焦点圈在不同底色上的对比度，归界面配色。决定方向键是否同时改选，归交互设计。

每项技能都能自查本职工作。只要意见就保留原件，要求改动时再按范围实施。证据不足以区分原因时，先核对最能改变判断的一份材料，例如同一页的宽屏和窄屏截图。

## 单独使用与组合

可以点名技能。支持自动选择的工具也可以[根据名称和描述加载](https://agentskills.io/home#how-do-agent-skills-work)，实际调用取决于客户端和当前任务。下面每行都是独立委托。

```text
这款试字工具像套了模板。用字形本身做出两种美术方向，先给我看局部试排。
从专业审美角度评评这两版试字工具，给独立出版人用你选哪个？先别改。
沿用选定的方向做出试字页，看看手机上换成更长的句子会怎样。
给陶艺课小程序定一套封面风格。照片和插画，哪种更能让新手想试试？选一种，写给创作者。
给校样台做深浅主题，订单同时被选中又有异常时，两种状态都要认得出。
交接班老是漏看结果待确认的订单。分析原因，设计一个验证改法的任务。
请用 data-visualization 检查这张月报的分母和断采标注，只给审查意见。
```

- **新产品**只给用途时，视觉设计可以从构思做到具体页面。只要方向、创作说明或局部试排时，交到这一步就够了。按现有规范修正断行也可以单独委托。
- **工作台**需要同时设计布局和操作时，可以组合视觉与交互设计。图表原样保留时，调整周边面板无需重做图表。专门核对数据表达时再用数据可视化。
- **沿用旧调用**时，已发布的三个原名仍有效。试用过独立 `art-direction` 的用户可改用 `visual-design`，单独评价已有作品可用 `design-critique`。若旧入口仍安装在客户端中，更新仓库不会自动将它移除。

[六项技能的精审入口](research/design-skills-architecture.md#六项技能的精审入口)把每份主稿、参考资料和相邻用例放在一起。可从[《等一口气》的三组试作](research/design-skills-architecture.md#等一口气的三组试作)看同一委托在不同架构下的成品。[视觉设计重建](research/visual-design.md#从原型到仓库里的六项技能)和[七项技能阶段的记录](research/design-skills-refactor.md)保留了此前的分工和试用结果。

## 安装与语言

从源码选择需要的完整技能目录，导入工具或复制到其扫描位置。保留同目录中的 `references/`。支持 `.agents/skills/` 约定的工具可使用用户目录下的 `~/.agents/skills/` 或项目中的 `.agents/skills/`。更新已有安装前留意本地修改。无需安装仓库根目录、`evals/` 或 `research/`。[客户端发现机制](https://agentskills.io/client-implementation/adding-skills-support#where-to-scan)

每个技能以中文 `SKILL.md` 为唯一入口，按需读取 `references/` 中的中文参考资料。`agents/` 提供可选的界面元数据。技能之间没有强制依赖。

### 已发布版本

| v0.2.0 | 安装包 | 版本源码 |
| --- | --- | --- |
| `visual-design` | [下载 ZIP](https://github.com/Ethan-decoy/design-skills/releases/download/v0.2.0/visual-design-v0.2.0.zip) | [v0.2.0](https://github.com/Ethan-decoy/design-skills/tree/v0.2.0/visual-design) |
| `interaction-design` | [下载 ZIP](https://github.com/Ethan-decoy/design-skills/releases/download/v0.2.0/interaction-design-v0.2.0.zip) | [v0.2.0](https://github.com/Ethan-decoy/design-skills/tree/v0.2.0/interaction-design) |
| `data-visualization` | [下载 ZIP](https://github.com/Ethan-decoy/design-skills/releases/download/v0.2.0/data-visualization-v0.2.0.zip) | [v0.2.0](https://github.com/Ethan-decoy/design-skills/tree/v0.2.0/data-visualization) |

旧版校验值见[发布页](https://github.com/Ethan-decoy/design-skills/releases/tag/v0.2.0)的 `SHA256SUMS.txt`。

## 验证与反馈

[验证说明与用例](evals/README.md)分别检查技能选择、未点名的真实调用和成品表现。[视觉设计研究](research/visual-design.md)讨论怎样从内容发现构思、试排和复核。[艺术指导研究](research/art-direction.md)保留相关职业实践与作品案例。

欢迎反馈使用场景、实际加载的技能和产物表现。[提交反馈](https://github.com/Ethan-decoy/design-skills/issues)
