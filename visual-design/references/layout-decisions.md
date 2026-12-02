# 布局选型与复核

沿用项目网格对齐各区域的起点、列和间距。项目有多种网格时，用典型内容试排，选择能表达信息关系的一种。[Carbon 的内容层级与网格指导](https://www.carbondesignsystem.com/building-blocks/foundations/2x-grid/guidelines)

## 根据任务选结构

| 任务 | 结构与取舍 |
| --- | --- |
| 逐项核对同类记录 | 对齐共同字段与单位，使用易于跨行或跨列核对的表格。例如四班读数按检测项对齐班次和阈值。若窄屏仍需横向对比，将滚动限制在表格区域，并让读者知道正在看哪个项目。[USWDS 表格指导](https://designsystem.digital.gov/components/table/#guidance) |
| 反复挑选记录，再查看或编辑详情 | 空间充足且需要保留选取上下文时，将列表与详情并排。窄屏先显示当前任务所在的面板，给出返回列表的入口，保留选中对象及返回位置。[自适应列表与详情](https://developer.android.com/develop/adaptive-apps/guides/canonical-layouts#list-detail) |
| 围绕一个主要对象工作 | 将主要空间留给对象，把与当前对象相关的工具、注释或属性放在辅助区。空间缩小时，将仍需连续使用的控件留在操作路径上，低频设置移到有清楚入口的位置。[自适应辅助面板](https://developer.android.com/develop/adaptive-apps/guides/canonical-layouts#supporting-pane) |
| 按依赖顺序完成输入或确认 | 按实际步骤排出纵向顺序，把需要一并理解的字段放在一起。只有任务分支或内容复杂度需要时再拆页，让用户在返回修改时找回已有输入。[GOV.UK 问题页模式](https://design-system.service.gov.uk/patterns/question-pages/) |

## 用真实内容选择重排点

以照片复核页为例，试排确定照片区至少需要 520 px，记录列表至少需要 264 px。两区间距为 24 px，两侧各留 24 px，双列至少需 856 px。

检查断点两侧。保留标题、内容、主操作之间的关系，确认重排后仍能读出长名称、状态和单位，也能找到下一步。Web 项目适用 WCAG 2.2 AA 时，竖向阅读的页面还需按 1.4.10 核对等效 320 CSS px 宽度下的重排。为理解或使用而需要二维布局的局部内容可保留二维滚动，周边的标题、筛选和说明仍按各自要求重排。[WCAG 2.2 重排](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html)
