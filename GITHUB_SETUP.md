# GitHub Setup Guide

Complete guide to setting up your Job Recommender project on GitHub.

## 🔒 Security First: Files That Are Protected

Your repository is configured to **automatically exclude sensitive files**:

### `.gitignore` Protects:
- ✅ `.env` (all environment files with API keys)
- ✅ `__pycache__/` (Python cache)
- ✅ `venv/`, `env/` (virtual environments)
- ✅ `.vscode/`, `.idea/` (IDE settings)
- ✅ `*.log` (log files)
- ✅ `docker-compose.override.yml` (local Docker overrides)

### `.dockerignore` Protects:
- ✅ `.env` (environment files)
- ✅ `.git/` (Git history)
- ✅ `__pycache__/` (Python cache)
- ✅ Development files and documentation

## 📋 Step-by-Step GitHub Setup

### Step 1: Verify Your .env File is NOT Tracked

```bash
# This should return nothing (meaning .env is properly ignored)
git status | grep .env
```

If you see `.env` listed, **STOP** and run:
```bash
git rm --cached .env
```

### Step 2: Create .env.example (Safe Template)

Create a file called `.env.example` with this content:

```env
# Copy this file to .env and fill in your actual API keys
# Never commit the .env file to GitHub!

# OpenAI API Key (required)
OPENAI_API_KEY=sk-your_openai_api_key_here

# Firecrawl API Key (required)
FIRECRAWL_API_KEY=fc-your_firecrawl_api_key_here
```

### Step 3: Initialize Git (if not already done)

```bash
# Navigate to your project
cd C:\Users\victo\code\ca_projects\job_recommender

# Initialize git repository
git init

# Configure your identity
git config user.name "welovedata-ai"
git config user.email "victoriaemersonuk@outlook.com"
```

### Step 4: Add and Commit Files

```bash
# Check what will be committed (verify .env is NOT listed)
git status

# Add all files (respects .gitignore)
git add .

# Create initial commit
git commit -m "Initial commit: Job Recommender API with Docker support"
```

### Step 5: Create GitHub Repository

**Option A: Via GitHub Website**

1. Go to https://github.com/new
2. Repository name: `job-recommender`
3. Description: "AI-powered job recommendation system with FastAPI, Docker, and gpt-4o-mini"
4. Choose **Private** or **Public**
5. **DO NOT** initialize with README, .gitignore, or license (you already have these)
6. Click "Create repository"

**Option B: Via GitHub CLI** (if installed)

```bash
gh repo create job-recommender --private --source=. --remote=origin --push
```

### Step 6: Push to GitHub

After creating the repository, GitHub will show you commands. Use these:

```bash
# Add remote repository (replace USERNAME with your GitHub username)
git remote add origin https://github.com/welovedata-ai/job-recommender.git

# Rename branch to main
git branch -M main

# Push to GitHub
git push -u origin main
```

### Step 7: Verify Security on GitHub

Visit your repository on GitHub and verify:

1. ❌ `.env` file is **NOT** visible
2. ✅ `.env.example` **IS** visible
3. ✅ All Python files are present
4. ✅ `Dockerfile` and `docker-compose.yml` are present
5. ✅ Documentation files are present

## 🔍 Double-Check Security

Run these commands to ensure no secrets are committed:

```bash
# Search for potential API keys in git history
git log --all --full-history --source --all -- .env

# Check what files are being tracked
git ls-files

# Verify .env is in .gitignore
cat .gitignore | grep ".env"
```

## 📝 Recommended Repository Settings

### Add Repository Description

Go to your repo settings and add:
```
AI-powered job recommendation system using FastAPI, Docker, and OpenAI's gpt-4o-mini. Scrapes job listings, extracts structured data, and provides intelligent job matches based on candidate resumes.
```

### Add Topics/Tags

Add these topics to make your repo discoverable:
- `fastapi`
- `docker`
- `openai`
- `gpt-4o-mini`
- `job-recommendation`
- `machine-learning`
- `python`
- `api`

### Create a Good README Badge Section

Add to the top of your README.md:

```markdown
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/downloads/release/python-3130/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.120.0-009688.svg?style=flat&logo=FastAPI&logoColor=white)](https://fastapi.tiangolo.com)
[![Docker](https://img.shields.io/badge/docker-%230db7ed.svg?style=flat&logo=docker&logoColor=white)](https://www.docker.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
```

## 🔄 Regular Git Workflow

### Making Changes

```bash
# Check status
git status

# Stage specific files
git add filename.py

# Or stage all changes
git add .

# Commit with descriptive message
git commit -m "Add: feature description"

# Push to GitHub
git push
```

### Commit Message Conventions

Use clear, descriptive messages:

```bash
# Features
git commit -m "Add: Docker support with docker-compose"
git commit -m "Add: health check endpoint"

# Fixes
git commit -m "Fix: JSON parsing error with gpt-4o-mini responses"
git commit -m "Fix: environment variable loading in Docker"

# Updates
git commit -m "Update: requirements.txt with new dependencies"
git commit -m "Update: README with Docker instructions"

# Refactor
git commit -m "Refactor: job_agent.py into reusable function"
```

## 🌿 Branching Strategy (Optional)

For team development or experimental features:

```bash
# Create and switch to new branch
git checkout -b feature/new-feature

# Make changes and commit
git add .
git commit -m "Add: new feature"

# Push branch to GitHub
git push -u origin feature/new-feature

# Create Pull Request on GitHub
# After merge, switch back to main
git checkout main
git pull
```

## 🚨 Emergency: Accidentally Committed Secrets

If you accidentally committed your `.env` file:

```bash
# Remove file from git history
git rm --cached .env

# Commit the removal
git commit -m "Remove .env from repository"

# Force push (only if you're sure!)
git push -f origin main

# IMPORTANT: Regenerate your API keys immediately!
# Old keys are now exposed in git history
```

**Then:**
1. Go to OpenAI and regenerate your API key
2. Go to Firecrawl and regenerate your API key
3. Update your local `.env` file with new keys

## 📦 What Gets Committed

### ✅ Safe to Commit:
- `*.py` (all Python source code)
- `requirements.txt`
- `Dockerfile`, `docker-compose.yml`
- `.gitignore`, `.dockerignore`
- `*.md` (documentation)
- `*.sh`, `*.bat` (scripts)
- `.env.example` (template without real keys)

### ❌ Never Commit:
- `.env` (contains real API keys)
- `__pycache__/` (Python cache)
- `venv/`, `env/` (virtual environments)
- `*.log` (log files)
- `.vscode/`, `.idea/` (IDE settings)

## 🔐 Additional Security Tips

1. **Enable 2FA on GitHub**: https://github.com/settings/security
2. **Use SSH keys**: More secure than HTTPS
3. **Review commits**: Before pushing, always review what you're committing
4. **Use Git hooks**: Prevent committing sensitive files
5. **Scan for secrets**: Use tools like `git-secrets` or `trufflehog`

## 📚 Additional Resources

- [GitHub Git Cheat Sheet](https://education.github.com/git-cheat-sheet-education.pdf)
- [GitHub Security Best Practices](https://docs.github.com/en/code-security)
- [Conventional Commits](https://www.conventionalcommits.org/)

## ✅ Final Checklist

Before pushing to GitHub:

- [ ] `.env` is in `.gitignore`
- [ ] `.env.example` exists (without real keys)
- [ ] Ran `git status` to verify no sensitive files
- [ ] All tests pass locally
- [ ] Docker build succeeds
- [ ] Documentation is up to date
- [ ] Commit messages are clear

You're all set! 🚀

