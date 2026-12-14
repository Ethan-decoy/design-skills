# 设计技能背后的专业判断

2026-12-12 · [Design Skills v0.2.0](https://github.com/Ethan-decoy/design-skills/tree/5b9bcacd30e25f3e22ec6ce6712c4496a0b986d2) · 专业范围研究，未修改技能

**先分清专业判断，再决定哪些任务要独立调用。** 三个现有入口按用户要完成的事划分。视觉构思、颜色知觉和人因工程则是完成这些事时要借用的专业知识。同一个界面可能用到许多领域，某个领域也可以服务多个入口。

我会修正上一轮「三个技能够用」的判断。三个入口能承接常见委托，至于能否充分指导创作和评价，还缺少证据。最值得先验证的分界在于「选择作品要表达什么」与「把选定的方向做到位」。这两项工作可以分别委托、分别失败。

## 先读三个入口实际在教什么

| 现有入口 | 能直接照着做的判断 | 仍主要依赖模型已有经验的判断 |
| --- | --- | --- |
| [视觉设计 V](../visual-design/SKILL.md) · [布局参考](../visual-design/references/layout-decisions.md) | 识别主次、同屏需要、空间和重排条件，按画面说明问题与影响 | 如何从题材提炼形式，如何选择有根据的风格，如何判断一个变化是在增强还是干扰作品 |
| [交互设计 I](../interaction-design/SKILL.md) · [状态参考](../interaction-design/references/states-and-focus.md) | 处理等待、失败、焦点、状态叠加和中断恢复 | 如何设计跨页分类和导航，如何评估反复操作的身体负担、交班分工和实际可用性 |
| [数据可视化 D](../data-visualization/SKILL.md) · [图表参考](../data-visualization/references/chart-decisions.md) | 判断是否作图，核对分母、尺度、缺测和选择范围 | 如何验证用户实际读懂了哪种关系，如何为跨报表、跨主题的数据建立一致色标 |

以 V 第 20 行为例，一段话跨越了色彩构成、状态语义、无障碍、图像裁切、图标造型和数据编码。对一句「配色不对」的反馈，可能需要修改色块面积、状态映射、文字对比度或图例范围。它们的检查办法和证据各不相同。

## 专业领域与三项技能的对照

以下是面向通用软件的工作分类。学科、设计实践和验证方法有交叉。组合成五组方便查找，不代表行业统一分类、岗位数或应创建的技能数。具体依据来自[视觉传达训练](https://www.design.cmu.edu/about-our-programs/undergraduate-degrees/communications)、[CS2023 人机交互课程](https://csed.acm.org/wp-content/uploads/2025/11/CS2023-Report.htm)、[服务团队的实际分工](https://www.gov.uk/service-manual/the-team/what-each-role-does-in-service-team)与[可视化设计的分层验证](https://www.cs.ubc.ca/labs/imager/tr/2009/NestedModel/)等。每行的问题和对本仓库的判断由本次研究归纳。

**方法**表示至少给了一项能用于选择、操作或复核的具体办法。**提及**表示只提示目标、约束或相邻问题。**—** 表示没找到直接指导，部分本来就不属于该入口。标注只评文字覆盖，不代表模型能力或专业水平。末列是 v0.2.0 中文正文行号，「参」指相应参考文件。

例如 V20 已要求比较强调色的面积与背景明暗，记作配色有方法。I16 提到触摸与指针，但没有让人核对命中区域或连续操作负担，记作物理工效学有提及。能做一项检查与掌握整个领域之间仍有距离。

### 美术与创作

| 专业判断 | 视觉 | 交互 | 数据 | 专家会追问什么 | 文本依据 |
| --- | --- | --- | --- | --- | --- |
| [造型观察与形式提炼](https://www.risd.edu/academics/experimental-and-foundation-studies/foundation-year-program) | 提及 | — | — | 能从内容中提取怎样的轮廓、比例和节奏？ | V16 |
| [视觉文化与品牌识别](https://www.artcenter.edu/academics/undergraduate-degrees/graphic-design/course-of-study/course-descriptions.html) | 提及 | — | — | 哪种形式有文化或行业依据？ | V8、16 |
| [艺术指导与创意开发](https://www.arts.ac.uk/subjects/communication-and-graphic-design/short-courses/art-direction/design-for-art-direction-online-short-course-lcc) | 提及 | — | — | 从什么视角表现这个产品？ | V8、16 |
| [设计批评与审美评价](https://artsandlanguage.risd.edu/intro-to-crit) | 方法 | — | — | 为什么感觉失衡、平庸或精致？ | V24、26 |

### 视觉传达

| 专业判断 | 视觉 | 交互 | 数据 | 专家会追问什么 | 文本依据 |
| --- | --- | --- | --- | --- | --- |
| [版式设计与视觉层级](https://www.artcenter.edu/academics/undergraduate-degrees/graphic-design/course-of-study/course-descriptions.html) | 方法 | 提及 | 方法 | 哪些内容应靠近，哪些应连续？ | V12–18、V参 · I8 · D16–18、D参 |
| [字体与中西文排印](https://www.w3.org/TR/clreq/) | 方法 | — | 提及 | 字形、单位和段落在换内容后还协调吗？ | V18、V参 · D22、D参 |
| [色彩设计与颜色知觉](https://www.albersfoundation.org/alberses/teaching/josef-albers/concerning-art-instruction) | 方法 | — | 方法 | 色彩面积、相邻底色和色阶在表达什么？ | V20 · D18 |
| [图像、插画与图标设计](https://www.arts.ac.uk/subjects/communication-and-graphic-design/short-courses/art-direction/design-for-art-direction-online-short-course-lcc) | 提及 | — | 提及 | 图像要保留哪段信息，符号能否读对？ | V20 · D18 |
| [设计系统与主题规范](https://www.carbondesignsystem.com/building-blocks/foundations/color/tokens) | 提及 | — | 提及 | 同一个颜色和组件跨页面还表示同一件事吗？ | V8、20、V参 · D18 |

### 人因与评估

| 专业判断 | 视觉 | 交互 | 数据 | 专家会追问什么 | 文本依据 |
| --- | --- | --- | --- | --- | --- |
| [认知工效学与知觉心理](https://iea.cc/about/what-is-ergonomics/) | 方法 | 方法 | 方法 | 用户需要记住什么，容易把什么认错？ | V12、18、20 · I8–16、I参 · D16–18、D参 |
| [物理工效学与运动控制](https://iea.cc/about/what-is-ergonomics/) | — | 提及 | — | 人在这台设备上能否准确、持续地操作？ | I16 |
| [组织工效学与工作流程](https://iea.cc/about/what-is-ergonomics/) | — | — | — | 换班和多人协作时责任怎样延续？ | 三份入口均未展开协作分工 |
| [无障碍与包容性设计](https://www.w3.org/TR/WCAG22/) | 方法 | 方法 | 提及 | 不同能力与输入方式下能否取得同一信息、完成任务？ | V20、V参 · I16、I参 · D18 |
| [用户研究与可用性评估](https://csed.acm.org/wp-content/uploads/2025/11/CS2023-Report.htm) | — | — | — | 目标用户实际做得更好了吗？ | 对照 V24、I20、D24 的自检范围 |

### 产品与交互

| 专业判断 | 视觉 | 交互 | 数据 | 专家会追问什么 | 文本依据 |
| --- | --- | --- | --- | --- | --- |
| [信息架构与导航](https://www.iainstitute.org/what-is-ia) | 提及 | 提及 | — | 用户按什么分类找到入口与记录？ | V12、V参 · I8、I参 |
| [内容设计与界面文案](https://www.gov.uk/service-manual/the-team/what-each-role-does-in-service-team) | — | 方法 | 提及 | 文字能否解释真实状态和下一步？ | I12–14、I参 · D18、22 |
| [交互设计与人机交互](https://csed.acm.org/wp-content/uploads/2025/11/CS2023-Report.htm) | — | 方法 | 提及 | 每一步能做什么，离开后怎样继续？ | I8–22、I参 · D18 |
| [动态设计与时间节奏](https://www.carbondesignsystem.com/building-blocks/foundations/motion/overview) | — | 方法 | — | 过渡在解释变化，还是延误下一步？ | I16 |

### 数据表达

| 专业判断 | 视觉 | 交互 | 数据 | 专家会追问什么 | 文本依据 |
| --- | --- | --- | --- | --- | --- |
| [统计推理与数据质量](https://service-manual.ons.gov.uk/data-visualisation/guidance/showing-uncertainty-in-charts) | — | — | 方法 | 这些数值真的可以比较吗？ | D12、16、24、D参 |
| [图形感知与信息可视化](https://www.cs.ubc.ca/labs/imager/tr/2009/NestedModel/) | 提及 | 提及 | 方法 | 需要图表吗？什么编码能让关系被正确读出？ | V20 · I16 · D10–24、D参 |

## 专业审美如何转化为可练习的能力

[罗德岛设计学院的基础训练](https://www.risd.edu/academics/experimental-and-foundation-studies/foundation-year-program)将绘画、设计和空间训练与讲评结合。[ArtCenter 的平面设计课程](https://www.artcenter.edu/academics/undergraduate-degrees/graphic-design/course-of-study/course-descriptions.html)涉及图像制作、字体、顺序叙事和跨媒介识别系统。[伦敦艺术大学的艺术指导课](https://www.arts.ac.uk/subjects/communication-and-graphic-design/short-courses/art-direction/design-for-art-direction-online-short-course-lcc)则把不同媒介组织到同一个视觉叙事里。对软件最有帮助的部分可以通过同一道题讲清。

沿用[字场实验](visual-design-experiments.md#四组作品中发生了什么)。同一款中文试字工具，可以提出以下几种工作要求。

| 在练什么 | 怎样做一次具体练习 | 怎样判断做到了 |
| --- | --- | --- |
| 观察与造型 | 拿掉品牌和装饰，只用字面、笔画和空白组织画面 | 能指出视觉重心在哪、哪个形态重复、哪里打破了节奏 |
| 创意与艺术指导 | 比较「先看一个字如何写成」与「先看整句排出来的效果」 | 两个方向改变了主角、比例和读法，能说明各自更适合哪种使用意图 |
| 视觉传达与制作 | 选一个方向，处理字格、混排、字距、光标与参数控件 | 在多种长度、宽度和状态下保持关键对应关系，避免装饰改变试样原意 |
| 设计批评 | 暂时撤去作者说明，请另一人描述首先看到了什么，再与原意比较 | 指出具体关系、影响和应保留的长处，能提出一项可比较的改动 |
| 审美研究 | 若要断言目标人群更喜欢某版，请目标人群独立评价 | 将视觉偏好与任务完成分开记录，允许平局和对不同维度的分歧 |

[Design Council](https://www.designcouncil.org.uk/resources/the-double-diamond/)把寻找不同答案与小规模测试、筛选联系起来。[RISD 讲评](https://artsandlanguage.risd.edu/intro-to-crit)强调作品回应了什么、传达了什么、怎样传达。[VisAWI 研究](https://www.uni-muenster.de/OWMS/uploads/drafts_thielsch/pdf/moshagen_2010.pdf#page=2)从整体简洁与秩序、变化、色彩和制作质量等维度测量受访者对网站的审美感受。它能帮助设计评价问题，不能直接给软件截图算出客观美感分。

前次实验里，未读技能的方案把「风」的笔画与整句对应，现版方案把参数操作组织得更清楚。另一次双稿探索做出了蓝色扉页，作者却选回了突出整句的版本。这些样本能解释为什么值得分开研究构思、实现与选稿。每种条件样本有限，且由模型评议，尚未验证拆成多个技能会改善表现。

## 同一句「配色不对」可能指五件事

沿用校样台。蓝色表示当前订单、红色提示另一单异常。另假设产品开始提供深浅主题和一份按周异常率报表。以下是同一产品内不同的改动权限。

| 专业依据 | 要检查的关系 | 可以交付什么 |
| --- | --- | --- |
| [艺术色彩与构成](https://www.albersfoundation.org/alberses/teaching/josef-albers/concerning-art-instruction) | 满版高彩度品牌蓝是否抢过了异常提示？在整页上试着缩小蓝色面积，保留选中线索 | 真实内容上的配色样稿、主次与面积取舍 |
| [色彩科学与知觉](https://www.cie.co.at/publications/cie-2016-colour-appearance-model-colour-management-systems-ciecam16) | 观察条件与背景变化后层次是否仍然分明？涉及印刷色准时，还要知道显示器和工作环境 | 主题与设备测试条件，必要时另做测量与色彩管理 |
| [设计系统与语义色](https://www.carbondesignsystem.com/building-blocks/foundations/color/tokens) | 选中、焦点、异常、不可用各代表什么？如果同一单既选中又异常，两种意义能否共存？ | 语义色表、组件状态映射和深浅主题对照 |
| [数据编码](https://colorbrewer2.org/learnmore/schemes_full.html) | 异常率从低到高适合顺序色阶。若显示相对目标的正负偏差，才有理由以目标为中点设计发散色阶 | 取值域、色标、图例与例外值约定 |
| [无障碍与辨认](https://www.w3.org/TR/WCAG22/#distinguishable) | 是否只靠颜色传达状态？相同颜色用于小字和图形时，适用的要求有什么不同？ | 对比度记录、文字或形状等补充线索和复测结果 |

举一个可复算的例子。取 [Carbon 成功色表中的一例](https://www.carbondesignsystem.com/building-blocks/foundations/color/tokens) `#24A148`，在纯白背景上按 [WCAG 相对亮度](https://www.w3.org/TR/WCAG22/#dfn-relative-luminance)计算，不透明平涂的对比度约 **3.35∶1**。它高于[传递必要信息的图形与相邻颜色间 3∶1 的门槛](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)，低于[普通正文 4.5∶1 的门槛](https://www.w3.org/TR/WCAG22/#contrast-minimum)。可以试用绿色勾号配深色状态文字。给整个主题一张「好看的色卡」仍不足以完成验收。

## 人因工程在屏幕内外分别判断什么

一批零件照片刚复核到一半就要交班，接班的人从哪一件继续？这个问题牵涉记忆、操作和分工。[国际工效学会（IEA）](https://iea.cc/about/what-is-ergonomics/)将人体工程学（工效学）与人因工程作为同义术语，关注人的福祉和整个系统的表现。它区分认知、物理和组织三个领域。[人机交互（HCI）](https://csed.acm.org/hci-cs-core/)与三者都有交集，研究人如何使用计算系统，涵盖需求研究、交互设计、原型和评估。

沿用[零件照片复核页](visual-design.md)的例子，假设增加批次趋势图和交班功能。可以从三个角度审查这项设计。

| 领域 | AI 能从现有材料核实什么 | 还需要什么证据 |
| --- | --- | --- |
| 认知工效学 | 从截图检查[照片和编号能否同时看到](../visual-design/SKILL.md)，[趋势图是否区分缺测与实测零](../data-visualization/SKILL.md)。运行界面后检查[中断返回时选中哪一件](../interaction-design/SKILL.md)。 | 让复核员中断后继续，观察是否选错零件、误读缺口。仅凭画面无法断言认知负荷下降。 |
| 物理工效学 | 在运行界面量取「通过」和「退回」的可点击区域及间距，记录逐件复核时指针要来回移动多少次。 | 观察实际设备上的握持姿势、手指可及范围和连续操作，结合误触记录与疲劳反馈评估负担。 |
| 组织工效学 | 对照岗位规则，用两个角色走查交班，检查待办事项、责任人和结果待确认的记录如何移交。 | 观察两班如何交接，结合交班记录追查漏检发生在哪一步。 |

**无障碍也要贯穿这条路径。** [W3C 强调残障用户能否平等参与](https://www.w3.org/WAI/fundamentals/accessibility-usability-inclusion/)。例如，网页按钮的指针目标可按 [WCAG 2.2 第 2.5.8 条](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html)检查 24 × 24 CSS 像素的最低尺寸及间距等例外。即使该项通过，仍需检查键盘能否完成交接、读屏软件能否读出待办状态，并[邀请使用辅助技术的复核员试用](https://www.w3.org/WAI/test-evaluate/involving-users/)。

**可用性评估要把结论落在使用结果上。** [ISO 9241-11](https://www.iso.org/standard/63500.html)关注特定用户在具体情境下达成目标的[有效性、效率和满意度](https://csrc.nist.gov/glossary/term/Usability)。AI 走查可以确认「返回后仍选中同一件零件」。要说「新版让复核员更快、更准、更满意」，可参照 [NIST 的可用性测试方法](https://www.nist.gov/programs-projects/usability-testing)，让有代表性的复核员在两个版本中完成难度相当的任务，比较用时、正确完成率和主观评价。

## 什么情况才值得拆成独立技能

[Agent Skills 的编写建议](https://agentskills.io/skill-creation/best-practices#design-coherent-units)强调围绕能独立完成、又能与其他技能配合的工作划分范围。拆得太细会让一个小任务需要加载许多入口，范围太宽又难以准确选择。基于这套仓库原有的自动触发诉求，我会用三个问题初筛。

1. 用户会不会单独提出这项委托，而且无需顺带改完整个界面？
2. 是否有一套不同的专业判断、所需材料和能独立验收的成果？
3. 能否说清和它最像的另一类请求为什么不需要启动它？

| 用户可能说的话 | 所需的独立成果 | 暂定处理与相邻边界 |
| --- | --- | --- |
| 「这款出版工具应该是什么气质？先试视觉方向，别写页面。」 | 参考依据、真实内容试排、方向取舍 | **先测试艺术指导能否单列。** 已有设计系统下修一处断行，直接做排印。 |
| 「这页为什么显得廉价？告诉我该留什么，先别改。」 | 画面证据、优先改动和要保留的优势 | **测试专业讲评。** 现版已支持只评不改，先与加强现版审查段落比较。 |
| 「给全产品建立深浅主题，包括选中、焦点、异常和禁用。」 | 可复用的颜色角色、状态矩阵与验证样例 | **可单独验证色彩系统设计。** 单页强调色或图表颜色，分别回到视觉设计或数据编码。 |
| 「戴手套在手持终端连续复核，找出容易误触的步骤。」 | 设备与操作路径分析、测量和验证计划 | **专门的人因评估可独立委托。** 日常点击区和焦点问题仍随交互设计处理。 |
| 「按适用的无障碍要求检查整条提交流程。」 | 有范围和证据的逐项结果、缺口与复测方法 | **专项审计可独立委托。** 常规设计仍需保留基本可辨与可操作要求。 |
| 「给这张订单表加导出按钮，保持原样式。」 | 按项目约定可用的按钮与反馈 | 沿用界面约定。没有视觉方向选择、主题建设或新增图表的任务。 |

如果多个技能协作，按需要改变的对象分工。例如校样台中，业务规则决定什么叫异常，交互设计决定能否同时选中与异常，视觉设计决定这两种状态如何共存，数据可视化只有在需要表达或核验数据关系时才参与。若用户只要讲评，就不顺带改页面。

**优先验证艺术指导和视觉执行是否值得分开。** 这最直接回应上一轮作品趋同的问题。选一款新的中文阅读器，分别给三个委托，先定视觉方向、严格沿用现有方向排一页、只评审不修改。将当前版本、同一入口加按需参考、拆分入口三种方案放在相同内容和预算下比较。保持后两组的专业材料一致，才能区分「知识写得更好」与「拆开更有效」。

分别记录[实际加载了哪些技能](https://agentskills.io/skill-creation/optimizing-descriptions)和[成品是否改善](https://agentskills.io/skill-creation/evaluating-skills)。盲评时看方向是否适合读者、是否能从内容中辨认产品、限制条件有没有被破坏。若多了调用却只增加解释、装饰和不必要的改动，优先留在原入口的参考文件内。正式拆分前还需要跨产品复测。
