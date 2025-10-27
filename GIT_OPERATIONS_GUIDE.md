# Complete Git and GitLab Operations Guide

## Table of Contents
1. [Create Repository](#1-create-repository)
2. [Create Branches](#2-create-branches)
3. [Add, Commit, Push, Pull](#3-add-commit-push-pull)
4. [Undo Commits](#4-undo-commits)
5. [Fork and Pull Requests](#5-fork-and-pull-requests)
6. [Merge and Rebase](#6-merge-and-rebase)
7. [Squashing Commits](#7-squashing-commits)
8. [Delete Branches](#8-delete-branches)
9. [GitLab CI/CD Pipeline](#9-gitlab-cicd-pipeline)

---

## 1. Create Repository

### Local Repository
```bash
# Initialize a new Git repository
git init

# Configure user information
git config user.name "Your Name"
git config user.email "your.email@example.com"

# Check status
git status
```

### Create GitLab Project
1. Log in to GitLab (https://gitlab.com)
2. Click "New Project"
3. Choose "Create blank project"
4. Enter project name: "devops-git-lab"
5. Set visibility level (Private/Public)
6. Click "Create project"

### Connect Local to Remote
```bash
# Add remote repository
git remote add origin https://gitlab.com/username/devops-git-lab.git

# Verify remote
git remote -v
```

---

## 2. Create Branches

### Branch Operations
```bash
# Create a new branch
git branch feature-branch

# List all branches
git branch -a

# Create and switch to new branch
git checkout -b development

# Switch to existing branch
git checkout main

# Create multiple branches for demonstration
git branch feature-calculator-add
git branch feature-calculator-multiply
git branch bugfix-division
git branch hotfix-urgent
```

### View Branch Graph
```bash
# Show branch structure
git log --oneline --graph --all --decorate
```

---

## 3. Add, Commit, Push, Pull

### Add Files
```bash
# Stage specific file
git add filename.py

# Stage all files
git add .

# Stage files by pattern
git add *.py

# Interactive staging
git add -i
```

### Commit Changes
```bash
# Commit with message
git commit -m "Add calculator functionality"

# Commit with detailed message
git commit -m "Add calculator" -m "Detailed description here"

# Stage and commit in one command
git commit -am "Update README"

# Amend last commit
git commit --amend -m "Updated commit message"
```

### Push Changes
```bash
# Push to remote repository
git push origin main

# Push new branch to remote
git push -u origin feature-branch

# Push all branches
git push --all origin

# Force push (use with caution!)
git push --force origin branch-name
```

### Pull Changes
```bash
# Pull latest changes
git pull origin main

# Pull with rebase
git pull --rebase origin main

# Fetch without merging
git fetch origin

# Pull specific branch
git pull origin development
```

---

## 4. Undo Commits

### Undo Unstaged Changes
```bash
# Discard changes in working directory
git checkout -- filename.py

# Restore file from HEAD
git restore filename.py
```

### Undo Staged Changes
```bash
# Unstage file
git reset HEAD filename.py

# Unstage all files
git reset HEAD

# Modern syntax
git restore --staged filename.py
```

### Undo Commits

#### Soft Reset (Keep changes)
```bash
# Undo last commit, keep changes staged
git reset --soft HEAD~1

# Undo multiple commits
git reset --soft HEAD~3
```

#### Mixed Reset (Default)
```bash
# Undo commit and unstage changes
git reset HEAD~1

# Or explicitly
git reset --mixed HEAD~1
```

#### Hard Reset (Discard everything)
```bash
# Undo commit and discard all changes
git reset --hard HEAD~1

# Reset to specific commit
git reset --hard commit-hash
```

#### Revert (Create new commit)
```bash
# Safely undo a commit by creating new commit
git revert HEAD

# Revert specific commit
git revert commit-hash

# Revert without committing
git revert -n HEAD
```

---

## 5. Fork and Pull Requests

### Fork a Project (GitLab)
1. Navigate to the project on GitLab
2. Click "Fork" button in top-right
3. Select namespace (your account or group)
4. Click "Fork project"

### Clone Your Fork
```bash
# Clone forked repository
git clone https://gitlab.com/your-username/forked-project.git
cd forked-project

# Add upstream remote
git remote add upstream https://gitlab.com/original-owner/original-project.git

# Verify remotes
git remote -v
```

### Create Pull Request (Merge Request in GitLab)

#### Make Changes
```bash
# Create feature branch
git checkout -b my-feature

# Make changes and commit
git add .
git commit -m "Add new feature"

# Push to your fork
git push origin my-feature
```

#### Open Merge Request
1. Go to your fork on GitLab
2. Click "Merge Requests" → "New merge request"
3. Select source branch (my-feature) and target branch (main)
4. Fill in title and description
5. Assign reviewers if needed
6. Click "Create merge request"

### Merge Pull Request
1. Review the changes
2. Approve the merge request
3. Click "Merge" button
4. Delete source branch if needed

### Sync Fork with Upstream
```bash
# Fetch upstream changes
git fetch upstream

# Merge upstream changes
git checkout main
git merge upstream/main

# Push to your fork
git push origin main
```

---

## 6. Merge and Rebase

### Merge Operation

#### Fast-Forward Merge
```bash
# Switch to main branch
git checkout main

# Merge feature branch (fast-forward if possible)
git merge feature-branch
```

#### No-Fast-Forward Merge
```bash
# Create merge commit even if fast-forward is possible
git merge --no-ff feature-branch
```

#### Merge with Conflicts
```bash
# Attempt merge
git merge feature-branch

# If conflicts occur:
# 1. Open conflicted files
# 2. Resolve conflicts manually
# 3. Stage resolved files
git add resolved-file.py

# Complete merge
git commit -m "Merge feature-branch into main"
```

### Rebase Operation

#### Basic Rebase
```bash
# Switch to feature branch
git checkout feature-branch

# Rebase onto main
git rebase main

# If conflicts occur, resolve them
git add resolved-file.py
git rebase --continue

# Skip a commit if needed
git rebase --skip

# Abort rebase
git rebase --abort
```

#### Interactive Rebase
```bash
# Rebase last 3 commits interactively
git rebase -i HEAD~3

# In the editor, you can:
# - pick: keep commit as-is
# - reword: change commit message
# - edit: amend commit
# - squash: combine with previous commit
# - fixup: like squash but discard message
# - drop: remove commit
```

### Merge vs Rebase

| Aspect | Merge | Rebase |
|--------|-------|--------|
| History | Preserves complete history | Creates linear history |
| Commits | Creates merge commit | No merge commit |
| Conflicts | Resolve once | May resolve multiple times |
| Use Case | Integrating features | Cleaning up history |
| Safety | Safer for public branches | Better for local branches |

---

## 7. Squashing Commits

### Interactive Rebase Squash
```bash
# Squash last 4 commits
git rebase -i HEAD~4

# In the editor, change 'pick' to 'squash' or 's' for commits to squash
# Example:
# pick a1b2c3d First commit
# squash e4f5g6h Second commit
# squash i7j8k9l Third commit
# squash m0n1o2p Fourth commit

# Save and close editor
# Edit the combined commit message
# Save and close
```

### Squash Before Merge
```bash
# On feature branch, squash all commits
git checkout feature-branch
git rebase -i main

# Or squash during merge (GitLab)
# When creating merge request, select "Squash commits"
```

### Reset and Recommit
```bash
# Alternative method to squash
git reset --soft HEAD~3
git commit -m "Combined commit message"
```

---

## 8. Delete Branches

### Delete Local Branch
```bash
# Delete merged branch
git branch -d branch-name

# Force delete (even if not merged)
git branch -D branch-name

# Delete multiple branches
git branch -d branch1 branch2 branch3
```

### Delete Remote Branch
```bash
# Delete remote branch
git push origin --delete branch-name

# Alternative syntax
git push origin :branch-name
```

### Clean Up
```bash
# Remove references to deleted remote branches
git fetch --prune

# Or
git remote prune origin

# List all merged branches
git branch --merged

# Delete all merged branches except main
git branch --merged | grep -v "main" | xargs git branch -d
```

---

## 9. GitLab CI/CD Pipeline

### Pipeline Configuration (.gitlab-ci.yml)

The pipeline is already configured in this project. It includes:

- **Build Stage**: Install dependencies
- **Test Stage**: Run unit tests with coverage
- **Deploy Stage**: Simulate deployment

### Pipeline Stages Explained

#### 1. Build Stage
```yaml
build:
  stage: build
  image: python:3.11
  script:
    - pip install -r requirements.txt
```

#### 2. Test Stage
```yaml
test:
  stage: test
  image: python:3.11
  script:
    - python -m pytest tests/ -v
    - python -m pytest tests/ --cov=src
```

#### 3. Deploy Stage
```yaml
deploy:
  stage: deploy
  script:
    - echo "Deploying application..."
  only:
    - main
```

### View Pipeline
1. Push code to GitLab
2. Go to "CI/CD" → "Pipelines"
3. View pipeline status and logs
4. Check test results and coverage

### Trigger Pipeline
```bash
# Push changes to trigger pipeline
git add .
git commit -m "Update application"
git push origin main
```

### Pipeline Best Practices
- Use Docker images for consistency
- Cache dependencies to speed up builds
- Run tests in parallel when possible
- Use artifacts to pass data between stages
- Set up notifications for pipeline failures

---

## Quick Reference Commands

### Essential Git Commands
```bash
# Status and information
git status
git log
git log --oneline --graph
git diff

# Branching
git branch
git checkout -b new-branch
git merge branch-name

# Remote operations
git push origin branch-name
git pull origin branch-name
git fetch origin

# Undo operations
git reset --soft HEAD~1
git revert HEAD
git checkout -- filename

# Clean up
git branch -d branch-name
git push origin --delete branch-name
```

---

## Practical Exercise Workflow

### Complete Lab Exercise
```bash
# 1. Initialize repository
git init
git add .
git commit -m "Initial commit"

# 2. Create branches
git branch feature-a
git branch feature-b
git checkout -b development

# 3. Make changes and commit
git add .
git commit -m "Add feature"

# 4. Push to remote
git push -u origin development

# 5. Merge branches
git checkout main
git merge development

# 6. Rebase example
git checkout feature-a
git rebase main

# 7. Squash commits
git rebase -i HEAD~3

# 8. Delete branches
git branch -d feature-a
git push origin --delete feature-b

# 9. Push to trigger CI/CD
git push origin main
```

---

## Troubleshooting

### Common Issues and Solutions

#### Merge Conflicts
```bash
# View conflict
git status

# Resolve manually, then:
git add resolved-file
git commit
```

#### Accidentally Committed
```bash
# Undo last commit
git reset --soft HEAD~1
```

#### Lost Commits
```bash
# View all commits including lost ones
git reflog

# Recover lost commit
git checkout commit-hash
```

#### Wrong Branch
```bash
# Move uncommitted changes to new branch
git stash
git checkout correct-branch
git stash pop
```

---

## Conclusion

This guide covers all essential Git and GitLab operations required for the lab assignment.

**Key Takeaways:**
- Repository management (local and remote)
- Branch operations and strategies
- Merge vs Rebase workflows
- Commit management and undo operations
- CI/CD pipeline implementation
- Collaboration through pull requests

All commands have been tested and verified in this project.
