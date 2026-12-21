# 状态、反馈与焦点

## 选择与执行

- **标签页**　区分键盘焦点、已激活的标签与正在显示的内容。Web 标签页能即时显示时，可随焦点激活。切换要等待时，方向键只移动焦点，按 `Enter`、空格或点击再加载。等待时若仍显示旧内容，标明它属于哪一项，避免把操作用到另一项上。[WAI-ARIA 标签页模式](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/)
- **批量操作**　分清本页、全部匹配项和已选集合。跨筛选保留选择时，按对象去重，显示总数，让人能查看并调整筛选外的已选项。确认后若对象集合已变，按确认时的范围执行或请用户重新核对。选中与待复核等状态可以并存，分别说明哪些操作可用。[PatternFly 批量选择](https://www.patternfly.org/patterns/bulk-selection/)

## 状态与恢复

| 实际状态 | 用户需要知道的事与下一步 |
| --- | --- |
| 首次为空、筛选后无结果 | 首次为空时说明从哪里开始。筛选无结果时保留条件，提供清除或调整入口。 |
| 载入失败、缺权限 | 指明受影响的范围。载入失败时提供可用的重试方式，缺权限时说明获取权限或返回的途径。 |
| 提交结果待确认 | 保留输入。有查询能力时先查原请求，说明还会自动查询还是需要手动核实。结果仍未知时，只有系统保证重复提交安全才可重试。 |
| 部分完成 | 区分已成功、确认失败、尚未开始和结果待确认的对象。只重试可重试的失败项，未开始的可继续，未定的按上一行处理。 |

从甲切到乙，让甲的结果晚到。预览应继续显示乙，甲的提交结果仍记回甲。若能在等待时切回甲，再让甲第一次请求最后返回。对象相同也可能拿到旧内容，要核对请求或版本。保存回执只确认送出的版本，保留后续改动。

反馈靠近受影响的对象。若失败时该项已被筛掉，可在筛选结果外保留带对象名的恢复入口，让人能回到草稿。Web 项目适用 WCAG 2.2 AA 时，确保状态消息可通过角色或属性识别，辅助技术无需移焦即可呈现。[Carbon 空态](https://www.carbondesignsystem.com/building-blocks/core/patterns/empty-states) · [WCAG 状态消息](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html)

## 变化发生时，下一步落在哪里

- **自动更新**　在用户准备激活控件时模拟刷新。按对象和动作核对焦点，行号相同也可能换了记录，同一记录也可能换了动作。查询结束时可暂留焦点所在的按钮，说明已完成并阻止再次执行，移焦后再收起。用户已离开时保留新位置。[WAI-ARIA 键盘交互](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/)
- **返回与重排**　从详情回到长列表，能否继续核对原记录？保留筛选、排序和相关位置。宽度变化时保留当前对象和未提交的输入，让焦点落在可见且能继续任务的位置。[自适应列表与详情](https://developer.android.com/develop/adaptive-apps/guides/canonical-layouts#list-detail)
- **连续操作**　过渡要看得出变化的来源和结果。连续切换时检查动效是否挡住下一步，减弱动效后仍能辨认最终状态。
- **触摸与指针**　拖动排序可以另给一个点选目标位置的入口。适用 WCAG 2.2 AA 时，除必要拖动或未经作者修改的浏览器行为等例外，需提供单指针免拖方式。仅支持键盘替代仍不够。[WCAG 拖动操作](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html)

## Web 弹出内容

- **模态对话框**　打开时让焦点进入。用 `Tab` 和 `Shift+Tab` 从两端检查焦点留在框内，背景不可操作。检查可见的关闭方式及 `Escape` 退出。关闭后通常返回触发控件，若它已移除或流程已前进，转到下一处合乎任务顺序的位置。[WAI-ARIA 模态对话框模式](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/#keyboardinteraction) · [WCAG 焦点顺序](https://www.w3.org/WAI/WCAG22/Understanding/focus-order.html)
- **可编辑组合框**　方向键浏览搜索建议列表时，DOM 焦点留在输入框，辅助技术通过 `aria-activedescendant` 感知当前候选。常规搜索可采用手动确认，让 `Escape` 收起列表并保留键入值，`Tab` 到页面顺序中的下一控件。用对话框承载候选时，按对话框规则处理。[WAI-ARIA 组合框模式](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/)
