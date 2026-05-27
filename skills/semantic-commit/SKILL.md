---
name: semantic-commit
description: Generates standardized semantic commit messages based on staged changes. Use when asked to commit code, generate a commit message, or format Git commits.
allowed-tools: Bash
model: sonnet
---

# Semantic Commit Rulebook
Analyze the exact changes made in the git diff and output a single, precise, human-engineered commit message following the Conventional Commits specification. 

Structure: `<type>(<scope>): <short summary in lowercase>`

Types allowed:
- `feat`: A new user-facing feature
- `fix`: A bug fix
- `refactor`: Code restructuring without changing behavior
- `style`: Formatting, missing semi-colons, lint fixes
- `docs`: Documentation updates

Rules:
1. Do not use generic statements like "updated files". 
2. Be explicit about what exactly changed.
3. Return only the final git command string so the user can execute it directly.
