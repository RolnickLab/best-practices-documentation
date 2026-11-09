---
description: protecting your technical and project knowledge.
---

# Learning with Coding Agents

!!! info "Last reviewed: 2026-10"

    Tools and practices in this area can change quickly. Check the date before relying on specifics.

## Process and product

Research produces two things:

<div class="grid cards" markdown>

- :material-school-outline:{ .lg .middle } **The process**

    ______________________________________________________________________

    Learning and building real skills.

- :material-file-document-multiple-outline:{ .lg .middle } **The product**

    ______________________________________________________________________

    Papers, datasets, discoveries.

</div>

We usually **evaluate the product**, because of the **assumption** that a **good process leads
to good results**.

The research world is already pushing for publishing speed.
**Agents make it even easier (and tempting) to skip the process and get a product**.

The lab's [hands-on approach](index.md#our-approach) exists to protect this process, as it is integral to the scientific method.

What should you do?

**Slow down**. Nothing is forcing you to run agents unsupervised. The time you save by
not reading the code will be paid back later, with interest, when you have to debug it.

## Why deep technical knowledge still matters

You still need to:

<div class="grid cards" markdown>

- :material-account-check-outline:{ .lg .middle } **Own it**

    ______________________________________________________________________

    You are responsible for your code and its consequences.

- :material-head-lightbulb-outline:{ .lg .middle } **Understand it**

    ______________________________________________________________________

    You cannot delegate what you do not understand.

- :material-wrench-outline:{ .lg .middle } **Fix it**

    ______________________________________________________________________

    When the agent gets stuck (it will), you'll have to debug, fix or refactor.

- :material-sitemap-outline:{ .lg .middle } **See the big picture**

    ______________________________________________________________________

    Systems and architecture remain your job.

</div>

Agents are a new abstraction layer, but an unusual one:

|                  | Compiler                      | Coding agent                         |
| ---------------- | ----------------------------- | ------------------------------------ |
| Abstraction over | Assembly                      | Your code                            |
| Output           | Deterministic                 | Probabilistic                        |
| When it fails    | We understand the layer below | You go one level down, into the code |

When an agent fails (and it will), you need deep technical knowledge, or your options become
quite limited.

### We learn through friction

**Deep technical knowledge does not come from typing syntax**.

It comes from struggling through problems: debugging, designing, getting it wrong and living with the consequences.

Agents remove most of the friction of writing code, which is convenient, but also a learning trap.

!!! quote ""

    Move from author to reviewer, not from author to spectator.

Make sure you stay in the driver's seat. You may write less code, but [read every line that ships](https://www.youtube.com/watch?v=YwZR6tc7qYg).

### So, should I still code by hand?

Yes, absolutely. If you enjoy it, even better!

It is essential while learning, and for the important parts of your project it's crucial.
The new skill to develop is knowing what, when and how to delegate
(see [What to Delegate](what_to_delegate.md)).

## Use the agent as a tutor

Agents can give you more information, faster. You still have to do the learning, and there is
no shortcut.

- Ask for an explanation, then ask why.
- Ask for evidence: documentation, sources, a test that proves the claim.
- Ask the agent to argue against its own solution.

## Deep project knowledge

**Your project should not be a black box**. You need a mental model of it to be able to:

- Find where and why things broke.
- Judge whether the agent's suggestion fits with your goals.
- Catch domain-specific errors, edge cases and subtle logic bugs.

!!! Info "Questions to ask yourself"

    - Does the code really do what you think it does? How do you know?
    - Can you defend your work in conversation, without a laptop?
        - The technical decisions?
        - The methodology?
        - Why the results are valid?
    - Is it still your research?
