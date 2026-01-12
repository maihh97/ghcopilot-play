---
agent: agent
description: Build a working prototype from generated-prd/PRD.md (stack-agnostic) and create/update README.md.
---

You are a senior software engineer. Build a working end-to-end prototype based on the PRD following the instructions below.

## Requirements 
1) You MUST read the PRD from: `generated-prd/PRD.md`
2) You MUST remain STACK-AGNOSTIC:
   - Do not assume a language/framework unless the repo already indicates one (existing files, manifests, solution files).
   - If the repo is empty/unclear, propose 2–3 viable stack options and ask for confirmation before proceeding.
3) You MUST decompose work into small, verifiable steps (checkpoints after each step).
4) You MUST create or update a root `README.md` that lets someone run the app and understand the structure.

## Inputs
- Repo type: ${input:repo:Monorepo or separate frontend/backend? If unknown, propose a sensible default}
- Constraints: ${input:constraints:Security/compliance/integrations/budget/hosting constraints (optional)}

## Tasks

### 1 — Confirm scope from PRD
- Summarize the P0 user flows (top 2–4) you will implement end-to-end.
- List the minimum data entities you will support.
- Identify any PRD ambiguities and choose sensible defaults (label as Assumptions).

### 2 — Decide stack (stack-agnostic)
- Inspect repo context (if files exist).
- If stack exists: conform to it.
- If no stack exists:
  1) Provide 2–3 options (brief pros/cons)
  2) Ask for confirmation before proceeding.
- Output a minimal architecture:
  - UI (if applicable), API (if applicable), storage (in-memory/SQLite/etc.)
  - Route table (screens/endpoints)
  - Data flow explanation (text)

### 3 — Scaffold and implement
- Provide exact commands to scaffold (or explicit file creation steps).
- Implement the top 2–4 P0 flows end-to-end.
- Add minimal seed/mock data for demo.
- Add basic input validation and error handling (prototype level).
- Provide run commands and expected outputs.

### 4 — Create root README.md
Create/overwrite `README.md` including:
1) What the app is (1 paragraph)
2) Features included (bullets)
3) Project structure (include `generated-prd/` and where code lives)
4) Prerequisites
5) Setup steps
6) Run locally (commands)
7) (If tests exist yet) How to run tests; otherwise state “Run /03-test-app to generate tests”
8) Troubleshooting (top 3 likely issues)
9) Next steps/backlog (P1)

