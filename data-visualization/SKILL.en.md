---
name: data-visualization
description: "Design, improve, or review standalone charts and data graphics in software interfaces. Use when the task calls for deciding whether to chart data, using graphics to see comparisons, trends, distributions, or relationships, or checking a chart's metric definitions, encodings, scales, and labels."
---

# Data Visualization

This is an English translation of [SKILL.md](SKILL.md). The Chinese original is the primary version for maintenance and validation.

## Decide whether a chart is needed

Match the deliverable to the request. Give the requested result for lookups, calculations, format conversion, and exports. Give a judgment and its basis when the user only asks if a chart is suitable or requests a review. Use text for a single conclusion and tables for item-by-item checks. Deliver a chart within what the data support if requested, or if the user leaves the format to you and a chart makes differences, trends, distributions, or relationships substantially easier to see.

Before charting or verifying, check the fields, units, granularity, time range, denominators, and aggregation that could affect the conclusion. Give verifiable results when material is incomplete, identify what is missing, and ask one focused question if needed. Label illustrative data. For chart choices, comparability, or reviewing against requirements, read [chart choices and verification (Chinese)](references/chart-decisions.md).

## Make the reading match the meaning of the data

Use a shared scale to compare magnitudes and preserve real time intervals on time axes. Use a zero baseline for bars whose lengths represent absolute values. Distinguish missing observations, measured zeroes, and estimates. Leave a labeled gap in line charts where collection was interrupted. Mark scale differences between adjacent charts.

Use sorting, alignment, and labels to help readers find important thresholds and anomalies. Give colors consistent meanings for categories, increasing values, or deviations from a baseline. Use line styles, symbols, or labels to distinguish series. Follow product state meanings. After filters or selections change, keep the title, summary, and chart on the same scope.

## Verify and review

When building or modifying a chart, check the units, scales, legends, and long labels at the actual viewing size. Check whether data gaps or incomplete periods could mislead readers.

Verify what the evidence supports. Recompute representative readings or comparisons from raw records using the metric definition. Check chart readings against summary tables using the same definitions and flag upstream aggregations still to verify. With a screenshot alone, check visible scales, encodings, labels, and hierarchy, and identify what additional data would help.

When reviewing, use the metric definitions and chart requirements from the user or project. Report evidence and conclusions from the actual chart, code, or data. Use established design practices to explain reading effects and tradeoffs. When asked to change the chart, use the confirmed definitions and check the result.
