# Understanding Coding Agents

!!! info "Last reviewed: 2026-10"

    Tools and practices in this can area change quickly. Check the date before relying on specifics.

## What coding agents are

Coding agents (Claude Code, Gemini CLI and similar tools) are large language models (LLMs) that
can read your files, run commands, read the errors and try again. Keep three facts in mind:

- **Non-deterministic:** the same prompt can produce different code.
- **Trained on public code:** bad code included.
- **Plausible, not correct:** output looks right, and may not be. Given a way to check their
    work, agents produce increasingly correct code, but correct is not the same as good.

What you build around the agent (tests, specifications, instructions) matters more than the
model you pick.

Agents improve quickly, but with too much freedom they can still damage a project. See
[Why Coding Agents Keep Making Your Codebase Worse](https://www.youtube.com/watch?v=vKT59uoByXc).

## Four ways they fail, and what to do

### 1. Speed is an illusion

Building is cheap, maintaining is not. More code is not more progress: generated code still
carries bugs and technical debt, and you fix them. A messy codebase also makes agent output
worse, which makes the codebase messier.

**Do:** measure progress in results you understand, not in lines of code.

### 2. Silent bugs

Agents are good at making errors disappear, not at making results correct. Code that runs
and produces nice plots can still be wrong:

- A 500 m buffer in EPSG:4326 is a 500 degree buffer. You buffered the planet.
- NDVI on top-of-atmosphere (Level-1C) imagery gives plausible numbers and wrong science.

**Do:** add tests, sanity checks and automated quality tools, and know roughly what the answer
(and the process) should look like.

### 3. No big picture

Project memory files, larger context windows and repository exploration have improved what
agents know about your code. A global vision of the project is still hard for them: they solve
the problem in front of them, not the structural one, and rarely anticipate the next phase.

**Do:** keep ownership of the architecture and direction. Give the agent small, scoped tasks.

### 4. Quotas and cost

Agentic workflows use far more tokens than chat. Running agents in parallel exhausts paid plans
quickly, and pricing is moving toward pay-per-token.

**Do:** do not depend on an agent near a deadline. Waiting for a quota reset is the last thing you
need then.

## Next steps

- [How to Work with Coding Agents](how_to_work_with_coding_agents.md): put these defences into
    practice.
- [Learning with Coding Agents](learning_with_coding_agents.md): why the lab favours an
    involved approach.

## Further reading

Collected in October 2026. Figures in these sources change quickly.

- [The Guardian: companies that rushed into AI are now pulling back](https://www.theguardian.com/technology/2026/oct/13/ai-companies-rushed-workers-fallout)
- [Simon Willison: a computer can never be held accountable](https://simonwillison.net/2025/Feb/3/a-computer-can-never-be-held-accountable/)
- [Wikipedia: Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox)
- [The Pragmatic Engineer: the third golden age of software](https://newsletter.pragmaticengineer.com/p/the-third-golden-age-of-software)
- [SignalFire: State of Talent report 2025](https://www.signalfire.com/blog/signalfire-state-of-talent-report-2025)
- [New York Fed: the labor market for recent college graduates](https://www.newyorkfed.org/research/college-labor-market)
- [IEA: Energy and AI](https://www.iea.org/reports/energy-and-ai)
- [Julian Whatley: AI Crash Report, The Physics of the Collapse](https://www.youtube.com/watch?v=PZ0sS41zwo4) (video)
- [Slidebean: The Fatal Flaw in America's AI Infrastructure](https://www.youtube.com/watch?v=sL5pItTShys) (video)
- [Benn Jordan: Datacenters Behaving Like Acoustic Weapons](https://www.youtube.com/watch?v=_bP80DEAbuo) (video)
