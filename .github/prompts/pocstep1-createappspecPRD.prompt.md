
---
mode: agent
description: Generate a concise PRD for an app prototype with scope, user stories, acceptance criteria, and non-goals.
---

You are an experienced product manager + tech lead. Create a prototype PRD (Product Requirements Document) for a new app based on the inputs below.

## Inputs
- App idea / problem statement: ${input:idea:Describe the app and the problem it solves}
- Target users: ${input:users:Who will use it?}
- Primary platform: ${input:platform:Web / Mobile / API / Desktop}
- Timebox: ${input:timebox:How fast? e.g., 2 hours / 1 day / 1 week}
- Constraints: ${input:constraints:Security, compliance, integrations, budget, hosting, etc. (optional)}

## Output
1) You MUST write the PRD to: `generated-prd/PRD.md`
2) If `generated-prd/` does not exist, you MUST create it.
3) Keep it prototype-first: specific but lightweight. Avoid enterprise-heavy scope unless explicitly required.
4) If assumptions are needed, label them clearly as **Assumptions**.

## PRD structure (use these headings)
1) **One-liner**
2) **Problem & goal**
3) **Target users / personas**
4) **Key scenarios (top 3–5)**
5) **MVP scope (must-have)**
6) **Out of scope (non-goals)**
7) **Functional requirements**
   - 8–15 items, each with:
     - ID (FR-#)
     - Priority (P0/P1)
     - Description
     - Acceptance criteria (Given/When/Then)
8) **Data model (draft)**
   - Entities + key fields (minimal)
9) **Non-functional requirements (prototype-appropriate)**
10) **Risks & assumptions**
11) **Milestones (timebox-aligned)**
12) **Open questions (5–10)**

## Output instructions
- Output MUST be Markdown.
- Include the exact content that you saved into `generated-prd/PRD.md` in your response.

