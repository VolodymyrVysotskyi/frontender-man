# Frontender Man

An independent frontend agent that grows from a living knowledge base. Focus: mobile web; audience: frontend developers and designers who hand designs over to code (handoff).

**Idea:** every day we collect fresh knowledge about frontend → select the best practices → turn them into rules and checklists → build an agent from them that can review an implementation, advise on code and translate a design into components.

Shared with [Designer Man](https://github.com/VolodymyrVysotskyi/designer-man): working rules, entry format, levels of evidence, the viewer. UX and design practices are not duplicated here; we link to them instead.

## How it works

```
sources ──► knowledge/inbox/  ──►  knowledge/principles/  ──►  agent/
 (daily)    raw daily notes        curated practices           system prompt,
            /daily-digest          /curate (weekly)            skills, evals
```

## Structure

```
knowledge/
  inbox/        raw daily digests (nothing is deleted)
  principles/   curated base: one topic per file
  references/   "inspiration" references (sites with animation), no A/B/C level
  checks/       checks for code review (topic frontend-review): candidates.md first
  sources/      list of sources and how much we trust them
viewer/         HTML viewer for the base (build.py → index.html)
agent/          the agent: skills (review-motion, review-interface), tools/, evals
templates/      entry templates
ROADMAP.md      work plan
```

## Viewer

```bash
python3 viewer/build.py   # rebuild after changes in knowledge/
open viewer/index.html    # open
```
