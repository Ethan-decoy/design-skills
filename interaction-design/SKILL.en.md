---
name: interaction-design
description: "Design, implement, or walk through software navigation and behavior. Organize menus and entry points, specify controls, focus, linked views, state transitions, and failure recovery. Skip layout alone and user study planning alone."
---

# Interaction Design

This is an English translation of [SKILL.md](SKILL.md). The Chinese original is the primary version for maintenance and validation.

Start where users would recognize an entry point. Use business rules and system capabilities to define completion. For menu grouping, labels, or routes from several entry points, read [navigation and information organization (Chinese)](references/navigation.md). If a narrow screen just pushes an entry out of view, keep its route and fix the layout first.

## Make the outcome predictable

- **When does it take effect?** Distinguish browsing, selecting, and acting. An inexpensive, instant preview can follow focus. Consider explicit activation if passing through options would repeatedly start slow requests or change data.
- **Which items are affected?** When users change pages or filters, can they tell whether hidden selections count? For linked views, decide what changes, what stays fixed, and what clearing the selection or filter restores.
- **What can be reversed?** Frequent, easily reversible actions can take effect immediately with undo. For actions with serious consequences that are hard to reverse, let users check the scope and exceptions first, especially when a batch can only be undone item by item.

## Help users continue

Distinguish acknowledgment, an uncertain outcome, and a confirmed result. Explain what the system will do next and when users need to act. Preserve input on failure. Make unfinished items and recovery paths discoverable even after filtering or closing the panel. Offer cancellation, undo, and retry only as supported.

For bulk selection, asynchronous feedback, empty states, focus, return paths, dragging, or motion, consult the relevant sections of [states, feedback, and focus (Chinese)](references/states-and-focus.md).

## Walk through and deliver

When building or improving an interaction, implement the key path and relevant branches in the requested plan, prototype, or working interface. Where safe to test, use the intended input methods to complete the task. Revisit relevant interruptions, returns, and recovery.

When the interface updates on its own, try the next action the user intended before the change. Check focus, input, and selection. Will the next keypress or tap still act on the same item? Could viewing turn into submitting? If the user has moved on, leave focus with them.

For a review, prioritize severe consequences and frequent problems. Explain the starting state, action, feedback, and impact to justify tradeoffs and fixes. Screenshots can show entry points and visible states. Separate observations from inferences. With only code or static designs, explain how to verify timing and recovery.
