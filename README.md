# Simple Gemma Agent (Ollama)

A tiny chat agent for testing Git versioning and branches.

## Setup

1. Install [Ollama](https://ollama.com)
2. Pull the model:
   ```bash
   ollama pull gemma2:2b
   ```
3. Make sure Ollama is running (it usually starts automatically)

## Run

```bash
python3 agent.py
```

Type a question, get an answer. Type `quit` to exit.

## Git branching cheat sheet

```bash
# See branches
git branch

# Create and switch to a new branch
git checkout -b feature/my-change

# Make a change, then commit
git add .
git commit -m "Describe your change"

# Switch back to main
git checkout main

# Merge your branch into main
git merge feature/my-change

# Push to GitHub
git push -u origin main
git push origin feature/my-change
```
