# Design Skills · Software Interface Design

[中文](README.md) · [English](README.en.md)

Independent [Agent Skills](https://agentskills.io/specification) for conceiving, building, and reviewing software interfaces. Choose by the work you want delivered.

**The current source contains seven skills and has not been released.** The [v0.2.0 release](https://github.com/Ethan-decoy/design-skills/releases/tag/v0.2.0) contains the original Visual Design, Interaction Design, and Data Visualization skills. Use this checkout to try the revised collection.

## Choose by decision and evidence

Identify the decision the user needs. A page can contain charts, colors, and controls while the request concerns only one of them. Combine skills when the work calls for independently verifiable outcomes.

| Request | Skill | Evidence of a useful result |
| --- | --- | --- |
| Establish or change the product’s visual language | [art-direction · Art Direction](art-direction/SKILL.en.md) | A key scene conveys the intended feeling. The treatment can adapt to different content. |
| Turn content into screens and components | [visual-design · Visual Design](visual-design/SKILL.en.md) | Hierarchy and grouping survive actual sizes, reflow, and content changes. |
| Decide how interface colors work together | [color-design · Interface Color Design](color-design/SKILL.en.md) | Colors work on their actual backgrounds and in the relevant themes and states. |
| Organize navigation and determine how the system responds | [interaction-design · Interaction Design](interaction-design/SKILL.en.md) | The path identifies the target, feedback, and recovery at each relevant step. |
| Decide how to present and compare data | [data-visualization · Data Visualization](data-visualization/SKILL.en.md) | The format serves a purpose. Readings, scales, and legends match the metric definitions. |
| Judge the aesthetics of existing work or choose a draft | [design-critique · Design Critique](design-critique/SKILL.en.md) | Visible details support or challenge a judgment, with strengths to preserve and costs of change. |
| Investigate errors or evaluate people's performance and experience | [human-factors · Human Factors and User Evaluation](human-factors/SKILL.en.md) | Observations are distinguished from hypotheses and grounded in the relevant users, tasks, feedback, or study plan. |

## When similar requests need different skills

- **“Which version is better?”** Choosing among directions during a creative assignment belongs to Art Direction. Judging existing drafts as a separate assignment belongs to Design Critique. Finding out what an audience prefers calls for user evaluation. Fixing a line break in the chosen draft calls for Visual Design.
- **“The color is wrong.”** Data Visualization decides which value a shade represents. Interface Color Design checks text against a fixed background. Visual Design can apply existing colors during layout.
- **“I can’t find the entry.”** Interaction Design handles where it belongs and what it is called. Visual Design handles an entry pushed off a narrow screen. User evaluation identifies where newcomers actually go astray.

Each skill checks its own work. Leave originals intact when asked for advice alone. For changes, follow the requested scope. If the cause is unclear, check the most informative evidence first, such as the same page at two widths.

## Use one skill or combine them

Name a skill directly or let a supporting tool [match names and descriptions](https://agentskills.io/home#how-do-agent-skills-work). Actual invocation depends on the client and task. Each line is a separate request.

```text
This type tester feels generic. Explore two directions based on the letterforms. Show small visual studies first.
Critique these two type testers for independent publishers. Which would you choose? Leave the originals intact.
Build the specimen page in the chosen style. Test a longer sentence on a phone.
Design light and dark themes for the proofing desk. An order can be selected and flagged at once.
We miss pending orders during shift changes. Investigate why and design a task to test improvements.
Use data-visualization to review the denominator and missing data labels in this monthly report. Feedback only.
```

- Combine Art Direction with Visual Design to explore a new direction and realize it in a screen. For a line break in an existing style, Visual Design is sufficient.
- Pair Visual Design with Interaction Design for workspace layout and behavior. Rearranging panels around unchanged charts leaves the charts intact. Use Data Visualization when the graphic or data meaning needs attention.
- All three original names remain valid. For a dedicated aesthetic critique previously requested through `visual-design`, try `design-critique`. Each original skill can still check and improve work within its own scope.

## Installation and language

Import the complete source folder of each skill you want or copy it to a location scanned by your tool. Include its `references/`. Tools following the `.agents/skills/` convention can use `~/.agents/skills/` for user scope or `.agents/skills/` for project scope. Check for local changes before updating. The repository root, `evals/`, and `research/` are unnecessary for installation. [Client discovery guide](https://agentskills.io/client-implementation/adding-skills-support#where-to-scan)

Each folder has one standard entry point, the Chinese `SKILL.md`. The linked `SKILL.en.md` files are translations. References in Chinese are read on demand. The `agents/` folder provides optional interface metadata. Each skill works without the others.

### Released version

| v0.2.0 | Archive | Versioned source |
| --- | --- | --- |
| `visual-design` | [Download ZIP](https://github.com/Ethan-decoy/design-skills/releases/download/v0.2.0/visual-design-v0.2.0.zip) | [v0.2.0](https://github.com/Ethan-decoy/design-skills/tree/v0.2.0/visual-design) |
| `interaction-design` | [Download ZIP](https://github.com/Ethan-decoy/design-skills/releases/download/v0.2.0/interaction-design-v0.2.0.zip) | [v0.2.0](https://github.com/Ethan-decoy/design-skills/tree/v0.2.0/interaction-design) |
| `data-visualization` | [Download ZIP](https://github.com/Ethan-decoy/design-skills/releases/download/v0.2.0/data-visualization-v0.2.0.zip) | [v0.2.0](https://github.com/Ethan-decoy/design-skills/tree/v0.2.0/data-visualization) |

Checksums are in `SHA256SUMS.txt` on the [release page](https://github.com/Ethan-decoy/design-skills/releases/tag/v0.2.0).

## Validation and feedback

The [evaluation guide and cases (Chinese)](evals/README.md) distinguish selection, observed invocation, and output quality. The [visual design research note (Chinese)](research/visual-design.md) explores how to express product character through the interface.

Share the use case, skills actually loaded, and result. [File an issue](https://github.com/Ethan-decoy/design-skills/issues)
