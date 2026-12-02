# CLAUDE.md

Read and follow [AGENTS.md](AGENTS.md) for all course architecture, scope rules, story anchor requirements, and Instructor/Student workflow boundaries.

Claude Code skills live under `.claude/skills/`:
- **Instructor Setup:** `.claude/skills/setup-statistics-class/SKILL.md`
- **Live Instructor Co-Pilot:** `.claude/skills/teach-statistics-class/SKILL.md`
- **Student Setup:** `.claude/skills/setup-candidate/SKILL.md`
- **Student Practice Coach:** `.claude/skills/practice-statistics/SKILL.md`

Always enforce Student Mode isolation: never expose `course/modules/` answer keys, `course/solutions/` reference implementations, or `.class/` notes during student coaching.
