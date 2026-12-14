# Platform-Specific Agent Prompts

Copy and paste these prompts into Antigravity, Claude Code, Gemini CLI, ChatGPT, or Cursor to start the right workflow immediately.

---

## 1. Google Antigravity / Gemini CLI

### Instructor Delivery Mode
```text
Activate kubernetes-skill in Instructor Mode. Check .class/progress.md and present Module 1 Beat 1.1 following instructor-steps.md and course/modules/01-kubernetes-fundamentals.md. Keep answers focused on live commands and Story Anchor beats, and never quiz the instructor.
```

### Candidate Self-Paced Practice & Resume Mode
```text
Activate kubernetes-skill in Candidate Mode. Check .practice/progress.md—skip any beats I already finished and guide me through the next beat one at a time using "The Restaurant, Fully Staffed" analogy, live checks, and one check question at a time.
```

### Failing-Test Gate & Incident Triage Drill
```text
Run a live break-and-fix incident drill using scripts/break.sh (or scripts/break.ps1 on Windows). Inject one fault silently, show me only the observed symptom, and coach me step-by-step using kubectl get/describe/logs or pytest output without spoiling the root cause first.
```

---

## 2. Claude Code

### Instructor Mode
```bash
claude "Use .claude/skills/teach-kubernetes-class/SKILL.md and instructor-steps.md to co-pilot Module 1 live."
```

### Candidate Mode
```bash
claude "Use .claude/skills/practice-kubernetes/SKILL.md to guide me through learn module 1 and check my deployment YAML with the 4-level hint ladder."
```

---

## 3. ChatGPT / Claude Web / Cursor (No Local Skills Loader)

```text
Read AGENTS.md in kubernetes-course first. Identify whether I am an Instructor or Candidate, anchor everything in "The Restaurant, Fully Staffed" & "Opening Night" stories (including where the analogy breaks), verify YAML/pipelines with hints before giving answers, and track weak areas for Candidate State / Daily Report.
```
