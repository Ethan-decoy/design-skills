# 图表选型与核验

## 让图形和数字各有用处

同一批维修单，找返工率最高的班次，可按返工率排列。问谁超出目标最多，先算各班实际率与目标率相差多少个百分点。问从哪班开始变差，保留时间顺序。[ONS 选图原则](https://service-manual.ons.gov.uk/data-visualisation/guidance/principles#when-to-use-data-visualisation)

**需要查数还是辨认形状？** 逐笔核对时按原单顺序列表，同列统一单位和精度。反复比较相邻几列，可把数字对齐，减少来回找行。只需认出某个点的读数，可以就近标注。若已有直接读数，试着减弱网格。读者还要估计中间值或判断是否过线时，留住有用的参照。[表格指导](https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-tables/) · [坐标轴与网格](https://service-manual.ons.gov.uk/data-visualisation/guidance/axes-and-gridlines)

**两种关系都值得画吗？** 两期的值很接近，读者却要找出哪几项涨了、涨了多少，可以给带正负号的差值，把图形空间留给更难从数字看出的分布或构成。若还需判断当前水平，保留对应的原值。比较方向、幅度和水平时，最合适的表达可能不同。[直接表达差值的感知实验](https://pubmed.ncbi.nlm.nih.gov/31536003/)

**看完会记住什么？** 暂时放下标题里的判断，保留其中的数字、单位和比较范围。若标题讲转折，图里却只有终点显眼，试着把标注移到转折处，让前后两段能一起看。若证据不足，修正结论。[图文配合实验](https://dhkim16.github.io/chart-caption-takeaway/pdf/paper.pdf) · [ONS 图表文字](https://service-manual.ons.gov.uk/data-visualisation/guidance/chart-text)

## 按读图任务检查尺度

| 要读出的关系 | 怎样安排证据 |
| --- | --- |
| 大小与微小差距 | 跨图比绝对大小时共用尺度。柱长或从轴填起的面积表示数值时保留零基线。接近的数值可用点的位置比较，缩窄范围时标清刻度。只看各组内部走势时可分别定标，在图旁注明。 |
| 构成与局部变化 | 堆叠柱能交代整体构成。跨组比其中一段时，看它的起点是否对齐。顺序允许时把目标段放在柱底，顺序固定时可单独并排比较。中间段的上沿还受下层大小影响。[柱段感知实验](https://datavis.cs.columbia.edu/files/papers/talbot%20-%204%20experiments.pdf#page=5) · [排序](https://service-manual.ons.gov.uk/data-visualisation/guidance/ordering-in-charts) |
| 时间变化 | 时间轴保留真实间隔。月末待修件数是时点存量，可用折线。每月新收的件数是期间累计量，可用柱。标出未完周期，比较累计量时对齐已过时段。天然不等距的观测按实际时刻标点，定期采集中断时标明缺口，区分缺测、实测零与估算值。[存量与流量](https://service-manual.ons.gov.uk/data-visualisation/chart-types/choosing-a-chart-type#stock-or-flow-data-in-change-over-time-charts) · [折线](https://service-manual.ons.gov.uk/data-visualisation/chart-types/line-chart) |
| 分布与长尾 | 少量观测可逐点排开。比较两组时长的直方图，采用相同的等宽分组和边界。两组样本量悬殊时，比形状用各区间占本组的比例，比工作量用件数。[直方图](https://www.itl.nist.gov/div898/handbook/eda/section3/histogra.htm) |
| 两个变量的关系 | 散点图中每个点的两个数应来自同一观测单位。看点簇和离群点，确认汇总层级。地区均值之间的关系不能直接推到个人，也不能单凭相关推断因果。 |

## 核对结论需要的证据

先查会改变读数的单位、粒度、时间窗和聚合方式。百分比从 40% 到 45%，相差 5 个百分点，相对增幅为 12.5%。两期定义不同时先对齐口径，无法对齐就分列并说明限制。

**同一对象的前后变化。** 四人前测依次为 1、5、9、13 分。后测按人依次为 2、6、10、14 分，四人都进步。换成 14、2、6、10 分，只有一人进步。两种情况的均值都从 7 到 8。能按人匹配才连线或计算个人差值。只剩两列各自排序的成绩时，可以比较分布，不能按名次配对。[配对数据示例](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.1002128)

**总体与分组。** 两班工件互不重叠。甲班 2 件中 1 件返工，乙班 90 件中 9 件返工。全部工件的返工率是 10/92，约 10.9%。两个班次返工率的等权平均是 30%。只有这两个百分比且不知道各班权重，无法还原总体率。核对图上总计、提示框和筛选后的分母。

分母的定义不变，各组人数或占比仍可能变化。若总体与分组走势相反，先核对权重。解释时让人既能读到两期总体值，也能找到哪些组的占比变了、这些组的水平如何。需要隔离构成影响时，可固定一套权重重算两期，注明所用参照，和实测值分开。[固定构成加权的原理](https://www.cdc.gov/nchs/hus/sources-definitions/age-adjustment.htm)

**估计区间。** 不确定性影响判断时，展示区间，说明它描述什么以及如何解读。两次估计各自的置信区间重叠，既不能证明相同，也不足以判断差异是否显著。检查差值的区间或适用的检验。缺少依据时，只描述点估计的差别。[ONS 不确定性指导](https://service-manual.ons.gov.uk/data-visualisation/guidance/showing-uncertainty-in-charts) · [区间重叠的反例](https://www2.census.gov/programs-surveys/acs/tech_docs/accuracy/2021_ACS_Accuracy_Document_Worked_Examples.pdf#page=9)

## 核验色阶、筛选与读数

沿用产品的状态含义。类别用色相区分，辅以线型、符号或标签。顺序量用明暗有序的色阶。异常率从低到高可用顺序色阶，异常率相对目标的偏差可用发散色阶，以零偏差为中点。[ColorBrewer 色阶分类](https://colorbrewer2.org/learnmore/schemes_full.html)

两张热图若各自把最大值涂成最深色，同色可能一边表示 2%，另一边表示 20%。跨图比大小时共享取值域、分级与图例。只读各区内部模式时可分别定标，在图旁注明。用纹理或标签区分缺测与最低值。

核验热图或表格底色时，把同一个值放入两组范围不同的记录，筛掉极值后再看一次。仍要跨组比绝对值时，同值应保持同色。颜色表达组内排名时，名次变化可以换色，图例要交代参照组。分级时用分界点本身和略低于它的值检查区间归属。

筛选后核对受影响的图形、标题、汇总与提示框。全局基准保持固定时，标清它与当前选区各自的范围。按显示尺寸检查长标签、刻度与图例能否正确对应。

发布复杂网页图表时，配简短说明，并让读者能从详细文字或可访问的数据表获得主要关系与必要读数。若关键信息只在悬停时出现，提供键盘和触屏也能取得的途径。[W3C 复杂图片指导](https://www.w3.org/WAI/tutorials/images/complex/)
