# Code Review Environment

A real-world code review environment where an AI agent reviews Python code diff hunks, classifies issues by type and severity, and writes corrected code. Three tasks from easy classification to hard fix generation.

## Action Space
- `action_type`: "classify_issue" | "suggest_fix" | "write_fix" | "skip"
- `hunk_id`: str
- `issue_type`: "bug" | "style" | "security" | "performance" | "none"
- `severity`: "critical" | "major" | "minor" | "info"
- `suggestion`: str

## Observation Space
- `hunks`: list of dict
- `current_hunk`: dict
- `task_id`: str
- `progress`: float
- `step_count`: int
- `last_feedback`: str

## Tasks
1. `easy_classify`: Classify 5 code diff hunks by issue type only (difficulty: easy)
2. `medium_severity`: Classify and rate severity of 8 hunks with fix suggestions (difficulty: medium)
3. `hard_write_fix`: Full review plus write corrected code for 12 hunks (difficulty: hard)

## Setup
```bash
pip install -e .
uvicorn my_env.server.app:app --reload --port 7860
python inference.py
```
