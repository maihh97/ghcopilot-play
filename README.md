# GitHub Copilot Features

## Learn the basics of Github Copilot
Go into the folders 01/02/03/04 to follow the steps to try out Github Copilot basic functionalities
For 05, it's an example/output from running custom prompts. Read the customisation capabiltiies section below. 

## Github Copilot Chat

Use natural language to interact with Github Copilot
### Chat modes

1. Ask mode: Q&A without changing files. Some useful prompts:
- Explain this repository/ How to run this repository
- Explain this code
2. Edit: Suggest direct changes to code (can work across multiple files)
3. Plan: Create steps by step actions to do a task, that Agent can use to execute
4. Agent: Autonomously execute the changes in the repository and the files

### Some useful commands
- `/fix` to fix errors
- `/tests` to generate tests
- `/explain` to explain selected code
- `/help` to show Help for GHCP

## Customisation Capabilities

### 1. Custom Prompts (.prompt.md files)
Located in [.github/prompts/](.github/prompts/), these reusable prompt templates provide structured workflows for common development tasks:

**Available Custom Prompts:**
- **[review-code.prompt.md](.github/prompts/review-code.prompt.md)** - Structured code review with risk analysis, correctness checks, and actionable suggestions
- **[create-readme.prompt.md](.github/prompts/create-readme.prompt.md)** - Auto-generate comprehensive README files for repositories
- **[pocstep1-createappspecPRD.prompt.md](.github/prompts/pocstep1-createappspecPRD.prompt.md)** - Create lightweight Product Requirements Documents for app prototypes
- **[pocstep2-buildapp.prompt.md](.github/prompts/pocstep2-buildapp.prompt.md)** - Build working prototypes from PRDs (stack-agnostic, checkpoint-driven)
- **[pocstep3-testapp.prompt.md](.github/prompts/pocstep3-testapp.prompt.md)** - Generate test plans, QA checklists, and automated tests

**How to use custom prompts:**
1. Type `/` in GitHub Copilot Chat to see available prompts
2. Select a prompt to load the template with input fields
3. Fill in the required parameters (e.g., app idea, target users)
4. Run in **Agent mode** for autonomous execution

**Example workflow:** Build a complete app using the 3-step POC workflow:
```
Step 1: /pocstep1-createappspecPRD → Generate PRD
Step 2: /pocstep2-buildapp → Build working prototype  
Step 3: /pocstep3-testapp → Create tests & QA checklist
```

### 2. Custom Agents (.agent.md files)
Located in [.github/agents/](.github/agents/), custom agents are specialised AI assistants with specific tools and behaviors:

**Available Custom Agents:**
- **[Tester-Agent.agent.md](.github/agents/Tester-Agent.agent.md)** - Expert test engineer that generates minimal test plans for web apps
  - **Tools enabled:** `fetch`, `githubRepo`, `search`, `usages`
  - **Model:** Claude Sonnet 4
  - **Capabilities:** 
    - Creates test plans for features or refactoring
    - Generates unit, performance, and regression tests
    - Documents test data, environment requirements, and pass/fail criteria
    - Includes handoff to execute test plans via Agent mode
  - **Output:** Markdown test plans with requirements, essential tests, and edge cases

**How to use custom agents:**
1. Click the drop down menu next to the model to access the custom agent 
2. Select `Tester-Agent` to activate the specialized testing assistant
3. Describe your feature or refactoring task

### 3. Copilot Instructions (.github/copilot-instructions.md)
The [.github/copilot-instructions.md](.github/copilot-instructions.md) file provides repository-specific context to GitHub Copilot, ensuring consistent behavior across all interactions.

**What it contains:**
- **Repository Purpose:** Defines this as a learning/demonstration repo for GitHub Copilot
- **Architecture Rules:** Exercise progression pattern, folder structure conventions
- **Code Conventions:** Intentionally incomplete code patterns (TODO comments, `pass` statements)
- **Workflow Guidance:** How to add new exercises, modify existing ones, create code examples

**Benefits:**
- Copilot understands the repo's teaching purpose
- Maintains consistency in code examples across exercises
- Prevents accidental completion of learning exercises
- Guides code generation to follow project patterns

**How it works:**
- Automatically loaded by GitHub Copilot when you work in this repository
- No manual activation required
- Visible in [.github/copilot-instructions.md](.github/copilot-instructions.md)

### 4. GitHub Copilot Tools
GitHub Copilot has access to various tools that extend its capabilities:

**Available Tools:**
- **`fetch`** - Retrieve content from URLs, APIs, or documentation
- **`githubRepo`** - Search and analyze GitHub repositories  
- **`search`** - Search across the workspace for code, files, or patterns
- **`usages`** - Find all usages of functions, classes, or variables
- **`read_file`** - Read file contents with specific line ranges
- **`grep_search`** - Fast text/regex search across workspace
- **`semantic_search`** - Natural language search for relevant code

**How tools enhance Copilot:**
- **Code Review:** Uses `search` + `usages` to analyze impact of changes
- **Test Generation:** Uses `read_file` to understand code before creating tests
- **Documentation:** Uses `fetch` to retrieve API docs or examples
- **Refactoring:** Uses `usages` to find all references before renaming

**Example:** When you ask Copilot to review code, it automatically:
1. Uses `read_file` to analyze the code structure
2. Uses `usages` to find where functions are called
3. Uses `search` to check for similar patterns
4. Generates comprehensive review with context-aware suggestions