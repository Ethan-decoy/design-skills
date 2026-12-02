# 状态、反馈与焦点

## 同一位置显示不同状态时

| 实际状态 | 读者需要知道的事与下一步 |
| --- | --- |
| 首次为空、筛选后无结果 | 首次为空时说明从哪里开始。筛选无结果时保留当前筛选条件，提供清除或调整入口。 |
| 载入失败、缺权限 | 载入失败时说明受影响的数据范围，提供实际可用的重试方式。缺权限时说明获取权限或返回的途径。 |
| 提交结果待确认 | 保留输入，说明正在等待确认。有状态查询能力时先查询结果，结果仍未知时按系统保证决定是否可以重试。已确认失败则告知可重试的范围。 |
| 有部分结果 | 说明哪些对象已成功、哪些待处理。重试时让用户能针对待处理的对象继续。 |

把状态说明放在受影响的区域或任务入口附近。Web 项目适用 WCAG 2.2 AA 时，检查状态消息能通过角色或属性被程序识别，使辅助技术能在焦点留在原位置时呈现消息。[Carbon 空态模式](https://www.carbondesignsystem.com/building-blocks/core/patterns/empty-states) · [WCAG 2.2 状态消息](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html)

## 恢复操作上下文和键盘焦点

- 列表到详情再返回时，用真实的长列表检查是否能继续核对原记录。保留筛选、排序和相关位置。宽度变化时保留当前对象和未提交的输入，并把焦点放到可见且能继续任务的位置。[自适应列表与详情](https://developer.android.com/develop/adaptive-apps/guides/canonical-layouts#list-detail)
- 对于 Web 模态对话框，打开后让焦点进入对话框。关闭时通常返回触发控件，若控件已移除或流程已进入下一步，把焦点放到合乎任务顺序的位置。用键盘走查顺序是否保留含义与可操作性。[WAI-ARIA 模态对话框模式](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/#keyboardinteraction) · [WCAG 2.2 焦点顺序](https://www.w3.org/WAI/WCAG22/Understanding/focus-order.html)
- 可编辑的 Web 搜索建议采用组合框与候选列表时，方向键浏览候选，DOM 焦点留在输入框，辅助技术通过 `aria-activedescendant` 感知当前候选。常规搜索可采用手动确认建议，让 `Escape` 收起列表并保留键入值，`Tab` 到页面顺序中的下一控件。用对话框承载候选时，按对话框的焦点规则处理。[WAI-ARIA 组合框模式](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/)

## 异常走查

连续切换时，检查迟到的反馈是否覆盖最新操作。提交超时且服务端可能已保存时，走查「结果待确认」提示及后续步骤，确认用户能继续核对结果且不会重复提交。
