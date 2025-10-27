# 🚀 DevOps Git & GitLab Operations Lab

[![GitHub](https://img.shields.io/badge/GitHub-Nishantxk-blue?logo=github)](https://github.com/Nishantxk)
[![Python](https://img.shields.io/badge/Python-3.11+-green?logo=python)](https://www.python.org/)
[![GitLab CI/CD](https://img.shields.io/badge/GitLab-CI%2FCD-orange?logo=gitlab)](https://gitlab.com)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## 📋 Project Overview

This repository demonstrates **comprehensive Git and GitLab operations** including advanced version control techniques and CI/CD pipeline implementation. Created as part of DevOps coursework to showcase practical Git skills.

### 🎯 What's Covered

✅ **Git Repository Management**
- Repository initialization and configuration
- Remote repository setup (GitHub/GitLab)

✅ **Branching Strategies**
- Creating and managing multiple branches
- Feature branches, bugfix branches, hotfix branches
- Branch visualization and navigation

✅ **Core Git Operations**
- Add, Commit, Push, Pull operations
- Staging and committing changes
- Remote repository synchronization

✅ **Advanced Operations**
- **Merge**: Fast-forward and no-fast-forward merges
- **Rebase**: Linear history management
- **Squashing**: Combining multiple commits
- **Undo Operations**: Reset, revert, and rollback techniques

✅ **Collaboration Workflows**
- Forking repositories
- Creating Pull/Merge Requests
- Code review process
- Branch management and cleanup

✅ **CI/CD Pipeline**
- GitLab CI/CD configuration
- Automated testing with pytest
- Multi-stage pipeline (Build → Test → Deploy)
- Code coverage reporting

---

## 🏗️ Project Structure

```
Devops/
│
├── src/
│   └── calculator.py          # Python calculator application
│
├── tests/
│   └── test_calculator.py     # Unit tests with pytest
│
├── .gitlab-ci.yml             # GitLab CI/CD pipeline configuration
├── requirements.txt           # Python dependencies
├── GIT_OPERATIONS_GUIDE.md    # Complete Git operations guide
└── README.md                  # This file
```

---

## 🐍 Python Application

A **simple calculator application** demonstrating:
- Object-oriented programming
- Unit testing with pytest
- CI/CD integration
- Code coverage reporting

### Features
- ➕ Addition
- ➖ Subtraction
- ✖️ Multiplication
- ➗ Division (with error handling)
- 🔢 Power operations

---

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- Git installed
- GitHub/GitLab account

### Installation

```bash
# Clone the repository
git clone https://github.com/Nishantxk/Devops.git
cd Devops

# Install dependencies
pip install -r requirements.txt

# Run the application
python src/calculator.py

# Run tests
python -m pytest tests/ -v

# Run tests with coverage
python -m pytest tests/ --cov=src --cov-report=term
```

---

## 📚 Documentation

Comprehensive documentation is available in [`GIT_OPERATIONS_GUIDE.md`](GIT_OPERATIONS_GUIDE.md), covering:

1. ✅ Creating Repositories (Local & Remote)
2. 🌿 Branch Management
3. 📝 Add, Commit, Push, Pull Operations
4. ↩️ Undoing Commits (Reset, Revert, Restore)
5. 🔀 Forking and Pull Requests
6. 🔗 Merge vs Rebase
7. 🗜️ Squashing Commits
8. 🗑️ Deleting Branches
9. 🔄 GitLab CI/CD Pipeline Setup

---

## 🔄 GitLab CI/CD Pipeline

The project includes a complete CI/CD pipeline configuration:

### Pipeline Stages

```yaml
stages:
  - build    # Install dependencies
  - test     # Run unit tests & coverage
  - deploy   # Deploy to production (manual)
```

### Features
- ✅ Automated dependency installation
- ✅ Unit test execution with pytest
- ✅ Code coverage reporting
- ✅ Code quality checks with pylint
- ✅ Manual deployment to production

---

## 🌳 Branch Structure

This repository demonstrates multiple branching strategies:

- `main` - Production-ready code
- `development` - Integration branch
- `feature-*` - Feature development branches
- `bugfix-*` - Bug fix branches
- `hotfix-*` - Critical fixes
- `demo-*` - Demonstration branches

---

## 🎓 Learning Outcomes

By working through this project, you'll learn:

1. **Version Control Mastery**
   - Git fundamentals and advanced operations
   - Branch management strategies
   - Collaboration workflows

2. **CI/CD Implementation**
   - Pipeline configuration
   - Automated testing
   - Deployment strategies

3. **Best Practices**
   - Commit message conventions
   - Code review processes
   - Documentation standards

---

## 🛠️ Technologies Used

![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)
![GitLab](https://img.shields.io/badge/GitLab-FC6D26?style=for-the-badge&logo=gitlab&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)

---

## 📖 Example Commands

### Basic Operations
```bash
# Check status
git status

# View commit history
git log --oneline --graph --all

# Create and switch to new branch
git checkout -b feature-new

# Stage and commit changes
git add .
git commit -m "Add new feature"

# Push to remote
git push origin feature-new
```

### Advanced Operations
```bash
# Merge with no fast-forward
git merge --no-ff feature-branch

# Rebase onto main
git rebase main

# Squash last 3 commits
git rebase -i HEAD~3

# Undo last commit (keep changes)
git reset --soft HEAD~1

# Delete branch
git branch -d branch-name
git push origin --delete branch-name
```

---

## 🤝 Contributing

This is a learning project, but suggestions and improvements are welcome!

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/improvement`)
3. Commit your changes (`git commit -m 'Add improvement'`)
4. Push to the branch (`git push origin feature/improvement`)
5. Open a Pull Request

---

## 📝 Assignment Details

**Course**: DevOps  
**Assignment**: Git and GitLab Operations Lab  
**Completed By**: Nishant Kasture  
**Email**: nishantkasture777@gmail.com  
**GitHub**: [@Nishantxk](https://github.com/Nishantxk)  
**Date**: October 27, 2025  

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

## 🌟 Show Your Support

If you found this project helpful, please give it a ⭐️!

---

## 📞 Contact

- **GitHub**: [@Nishantxk](https://github.com/Nishantxk)
- **Email**: nishantkasture777@gmail.com

---

<div align="center">
  <sub>Built with ❤️ for DevOps Learning</sub>
</div>
