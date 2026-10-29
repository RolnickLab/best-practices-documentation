# Learning with Coding Agents

!!! info "Last reviewed: 2026-10"

    Tools and practices in this can area change quickly. Check the date before relying on specifics.

## Process and product

Research produces two things: the product (papers, datasets, discoveries) and the process
(learning and building real skills). We usually evaluate the product, assuming a good process
leads to good results. Agents make it easy to skip the process and still get a product, and
research code already favours publishing speed over how results are obtained.

The lab's [involved approach](index.md#our-approach) exists to protect the process. Two things
are worth protecting: deep technical knowledge and deep project knowledge.

**Do:** slow down. Nothing forces you to run agents unsupervised. Time saved by not reading the
code is paid back, with interest, when you debug it.

## Why deep technical knowledge still matters

You still need to:

- **Own it:** you are responsible for your code and its consequences.
- **Understand it:** you cannot delegate what you do not understand.
- **Fix it:** when the agent gets stuck (it will), you debug, fix or refactor.
- **See the big picture:** systems and architecture remain your job.

Agents are a new abstraction layer, but an unusual one. Compilers work as an abstraction over
assembly because they are deterministic and we understand the layer below. Agents are
probabilistic, so when they fail you have to go one level down, into the code. They make you
faster at good decisions and bad ones alike.

## We learn through friction

Deep knowledge does not come from typing syntax. It comes from struggling through problems:
debugging, designing, getting it wrong. Agents remove the friction of writing code, which is
convenient and a learning trap.

**Do:** move from author to reviewer, not from author to spectator. You may write less code,
but read every line that ships.

### Should I still code by hand?

Yes. If you enjoy it, keep doing it. It is essential while learning, and for the important
parts of your project. The new skill to develop is knowing what, when and how to delegate (see
[What to Delegate](what_to_delegate.md)).

## Use the agent as a tutor

Agents can give you more information, faster. You still have to do the learning, and there is
no shortcut. To learn rather than copy:

- Ask for an explanation, then ask why.
- Ask for evidence: documentation, sources, a test that proves the claim.
- Ask the agent to argue against its own solution.

## Deep project knowledge

Your project should not be a black box. You need a mental model of it to:

- Find where and why things broke.
- Judge whether the agent's suggestion fits your goals.
- Catch domain-specific errors, edge cases and subtle logic bugs.

**Do:** check yourself regularly:

- Does the code really do what you think it does? How do you know?
- Can you defend your work in conversation, without a laptop: the technical decisions, the
    methodology, why the results are valid?
- Is it still your research?

## Next steps

- [How to Work with Coding Agents](how_to_work_with_coding_agents.md): a supervised workflow
    that keeps you in the loop.
- [Data Handling and Disclosure](data_and_disclosure.md): your responsibilities when you
    publish.
