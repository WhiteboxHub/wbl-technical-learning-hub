# AI Tool Compatibility Guide

All materials use plain **Markdown + Python 3.10+ stdlib** so the course works across AI tools or completely standalone.

| Tool | Entry Files Read | Skill / Workflow Support |
| :--- | :--- | :--- |
| **Claude Code** | `CLAUDE.md`, `.claude/skills/*/SKILL.md` | Automatic discovery of setup, live co-pilot, candidate setup, and student practice skills |
| **Antigravity IDE** | `AGENTS.md`, `CLAUDE.md`, `.claude/skills/*/SKILL.md` | Full workspace rule, skill, and terminal execution verification |
| **Codex / CLI Agents** | `AGENTS.md` | Point prompt to `.claude/skills/*/SKILL.md` for Instructor or Student Mode |
| `**` | Upload ZIP or paste `AGENTS.md` + module | Upload only `docs/student-guide.md`, `students/`, `exercises/`, `demos/` when sharing with students |
| **Standalone** | `README.md`, `docs/*`, `course/*`, `students/*`, `demos/*` | Runs fully without any AI assistant |

Instructor scripts ([course/modules/](../course/modules/00-session-intro.md)) and reference solutions ([course/solutions/](../course/solutions/README.md)) are separated from student guides, starter `# TODO` exercises, and practice banks ([docs/student-guide.md](student-guide.md), [students/](../students/learning-guide.md), [exercises/](../exercises/README.md)), and [practice-statistics](../.claude/skills/practice-statistics/SKILL.md) prohibits reading instructor materials or solutions.

