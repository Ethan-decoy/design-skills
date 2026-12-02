---
name: interaction-design
description: "Design, improve, or review software interactions. Use for UI/UX tasks involving task paths, control behavior, keyboard focus, state feedback, interaction timing, or recovery, including continuity across pages, panes, and window sizes."
---

# Interaction Design

This is an English translation of [SKILL.md](SKILL.md). The Chinese original is the primary version for maintenance and validation.

Use the task, existing interface, business rules, and system capabilities to identify the entry point, context, and sign of completion. When layout affects operation, identify what must be visible together, which actions depend on each other, and which item, inputs, and focus to restore when going back or reflowing.

## Connect actions with feedback

For key actions, identify the state, available actions, feedback, and next step. Cover waiting, partial completion, failure, and departure when relevant. Put feedback where users can connect it to the action. For asynchronous work, distinguish acknowledgment, an unconfirmed result, and a confirmed result. Match cancellation, undo, and retry to system capabilities. For uncertain results, empty states, returning between panes, or keyboard focus in popups, read [states, feedback, and focus (Chinese)](references/states-and-focus.md).

Choose immediate execution, undo, or confirmation based on frequency, consequences, and recoverability. After a failed save, retain input, explain what still needs saving, and offer a way to resume. When states coexist, give each a clear meaning and available actions. A record can be selected and awaiting review.

Use focus, spatial continuity, and appropriate transitions to express the start and result of an action. During a sequence of actions, watch whether feedback keeps up with input and whether users have to wait for a previous animation after the next step becomes available. Handle keyboard focus, touch, or pointer input as appropriate. Keep state changes recognizable with reduced motion. For chart filters or linked selections, specify what subset of the data changes and what to restore when the selection is cleared.

## Walk through and deliver

When building or improving an interaction, implement the main path and relevant branches in the requested flow design, prototype, or running interface. When there is an interactive artifact, start from the normal entry point and work toward the task goal. Check relevant returns, error recovery, or interruptions, and observe where input, selection, and focus end up.

When reviewing an existing interaction, describe in the conversation the user's starting state, their action, the observed feedback, where the flow is smooth or blocked, and what could improve it. Prioritize problems that affect task completion or repeatedly occur on frequently used paths. Screenshots can support judgments about entry points and visible states. Use a walkthrough or recording as evidence for responses, timing, and recovery. With only static material, mark those judgments as pending verification.
