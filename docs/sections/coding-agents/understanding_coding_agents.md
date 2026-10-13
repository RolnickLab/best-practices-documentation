# Understanding Coding Agents

!!! info "Last reviewed: 2026-10"

    Tools and practices in this area change quickly. Check the date before relying on specifics.

## What coding agents are

Coding agents (Claude Code, Gemini CLI and similar tools) are large language models (LLMs) that
can read your files, run commands, read the errors and try again. Keep three facts in mind:

- **Non-deterministic:** the same prompt can produce different code.
- **Trained on public code:** bad code included.
- **Plausible, not correct:** output looks right, and may not be.

What you build around the agent (tests, specifications, instructions) matters more than the
model you pick.

Agents improve quickly, but with too much freedom they can still damage a project. See
[Why Coding Agents Keep Making Your Codebase Worse](https://www.youtube.com/watch?v=vKT59uoByXc).

## Five ways they fail, and what to do

### 1. Speed is an illusion

Typing was never the bottleneck. Understanding the problem, design and decisions are, and agents
help much less there. More generated code means more bugs and technical debt, and you fix them.

**Do:** measure progress in results you understand, not in lines of code.

### 2. Nothing filters bad ideas

Code used to be expensive, so only the best ideas got built. Agents make everything cheap to
build, which leads to feature bloat, bad design stacked on bad design, and a codebase nobody
can manage, agents included.

**Do:** before asking for a feature, ask yourself whether you would have written it by hand.

### 3. Silent bugs

Agents are good at making errors disappear, not at making results correct. Code that runs
and produces nice plots can still be wrong:

- A 500 m buffer in EPSG:4326 is a 500 degree buffer. You buffered the planet.
- NDVI on top-of-atmosphere (Level-1C) imagery gives plausible numbers and wrong science.

**Do:** add tests and sanity checks, and know roughly what the answer should look like.

### 4. No big picture

Agents solve the problem in front of them, not the structural one. They do not know where your
project is going. Niche domains and less common libraries, like most of climate and
biodiversity research, remain weak spots.

**Do:** keep ownership of the architecture and direction. Give the agent small, scoped tasks.

### 5. Quotas and cost

Agentic workflows use far more tokens than chat. Running agents in parallel exhausts paid plans
quickly, and pricing is moving toward pay-per-token.

**Do:** never depend on an agent to meet a deadline.

## Next steps

- [How to Work with Coding Agents](how_to_work_with_coding_agents.md): put these defences into
    practice.
- [Learning with Coding Agents](learning_with_coding_agents.md): why the lab favours a
    conservative approach.

## Further reading

Collected in October 2026. Figures in these sources change quickly.

- [METR: task-completion time horizons of frontier AI models](https://metr.org/time-horizons/)
- [Cursor: scaling long-running autonomous coding](https://cursor.com/blog/scaling-agents)
    and [The Register's opinion on the result](https://www.theregister.com/2026/01/26/cursor_opinion/)
- [Anthropic: building a C compiler with a team of agents](https://www.anthropic.com/engineering/building-c-compiler)
- [Simon Willison: a computer can never be held accountable](https://simonwillison.net/2025/Feb/3/a-computer-can-never-be-held-accountable/)
- [The Pragmatic Engineer: the third golden age of software](https://newsletter.pragmaticengineer.com/p/the-third-golden-age-of-software)
- [New York Fed: the labor market for recent college graduates](https://www.newyorkfed.org/research/college-labor-market)
- [IEA: Energy and AI](https://www.iea.org/reports/energy-and-ai)
