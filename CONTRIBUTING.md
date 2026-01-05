# Contributing to Simple RAG System

First off, thank you for considering contributing to Simple RAG System! 🎉

It's people like you that make this project a great learning resource for the community.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [How Can I Contribute?](#how-can-i-contribute)
- [Development Setup](#development-setup)
- [Pull Request Process](#pull-request-process)
- [Style Guidelines](#style-guidelines)
- [Areas We Need Help](#areas-we-need-help)

## Code of Conduct

This project and everyone participating in it is governed by respect and professionalism. By participating, you are expected to uphold this code. Please report unacceptable behavior by opening an issue.

### Our Standards

- **Be respectful** and considerate in your communication
- **Be collaborative** and help others learn
- **Accept constructive criticism** gracefully
- **Focus on what's best** for the community and learners

## How Can I Contribute?

### Reporting Bugs 🐛

Before creating bug reports, please check existing issues to avoid duplicates. When you create a bug report, include as many details as possible:

**Bug Report Template:**
```markdown
**Describe the bug**
A clear description of what the bug is.

**To Reproduce**
Steps to reproduce the behavior:
1. Go to '...'
2. Run '....'
3. See error

**Expected behavior**
What you expected to happen.

**Screenshots/Logs**
If applicable, add screenshots or error logs.

**Environment:**
 - OS: [e.g. Windows 11, macOS 14, Ubuntu 22.04]
 - Python Version: [e.g. 3.10.5]
 - Ollama Version: [e.g. 0.1.6]
```

### Suggesting Enhancements ✨

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, include:

- **Clear title** and description
- **Use case** - Why is this enhancement useful?
- **Possible implementation** - If you have ideas on how to implement it
- **Examples** - Mock-ups or examples if applicable

### Your First Code Contribution

Unsure where to begin? Look for issues tagged with:
- `good first issue` - Simple issues perfect for beginners
- `help wanted` - Issues where we need community help
- `documentation` - Help improve our docs

## Development Setup

### Prerequisites

- Python 3.8+
- Git
- Ollama installed locally

### Setup Steps

1. **Fork the repository** on GitHub

2. **Clone your fork**:
```bash
git clone https://github.com/YOUR-USERNAME/simple-rag-system.git
cd simple-rag-system
```

3. **Create a virtual environment**:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

4. **Install dependencies**:
```bash
pip install -r requirements.txt
```

5. **Create a new branch**:
```bash
git checkout -b feature/your-feature-name
```

6. **Make your changes** and test them

7. **Commit your changes**:
```bash
git add .
git commit -m "Add: Brief description of your changes"
```

## Pull Request Process

### Before Submitting

- [ ] Test your changes thoroughly
- [ ] Update documentation if needed
- [ ] Follow the code style guidelines
- [ ] Add comments for complex logic
- [ ] Check that your code doesn't break existing functionality

### Commit Message Guidelines

Use clear and meaningful commit messages:

```
Add: New feature description
Fix: Bug fix description
Update: Changes to existing feature
Docs: Documentation changes
Refactor: Code refactoring
Test: Adding tests
```

**Examples:**
```bash
git commit -m "Add: Web interface using Streamlit"
git commit -m "Fix: PDF parsing error for encrypted files"
git commit -m "Update: Improve chunking algorithm efficiency"
git commit -m "Docs: Add troubleshooting section to README"
```

### Submitting the Pull Request

1. **Push to your fork**:
```bash
git push origin feature/your-feature-name
```

2. **Open a Pull Request** on GitHub with:
   - Clear title describing the change
   - Description of what changed and why
   - Link to any relevant issues
   - Screenshots/demos if applicable

3. **PR Template**:
```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Performance improvement

## Testing
Describe how you tested your changes

## Checklist
- [ ] My code follows the project's style guidelines
- [ ] I have tested my changes
- [ ] I have updated the documentation
- [ ] My changes don't break existing functionality
```

## Style Guidelines

### Python Code Style

We follow PEP 8 with some relaxations:

```python
# Good: Clear, descriptive names
def retrieve_relevant_chunks(query: str, top_k: int = 3) -> List[str]:
    """
    Retrieve the most relevant document chunks for a query.
    
    Args:
        query: The user's question
        top_k: Number of chunks to retrieve
        
    Returns:
        List of relevant text chunks
    """
    pass

# Bad: Unclear names, no docstring
def get_stuff(q, k=3):
    pass
```

### Code Organization

```python
# Imports organized by: standard library, third-party, local
import os
import sys

import chromadb
from sentence_transformers import SentenceTransformer

from .utils import chunk_text
```

### Documentation

- Add docstrings to all functions and classes
- Use type hints where appropriate
- Comment complex logic
- Update README.md for user-facing changes

### Testing

While we don't have formal tests yet, please manually test:
- Your changes work as expected
- Existing functionality isn't broken
- Edge cases are handled

## Areas We Need Help

### High Priority

1. **Web Interface** - Building a Streamlit or Gradio UI
2. **Multi-Document Support** - Managing multiple documents in one session
3. **Better Error Handling** - Graceful error messages and recovery
4. **Testing Suite** - Adding unit tests and integration tests

### Medium Priority

5. **Source Citations** - Showing which chunks answers came from
6. **Conversation Memory** - Remembering chat history
7. **Advanced Chunking** - Semantic chunking strategies
8. **Performance Optimization** - Making retrieval faster

### Nice to Have

9. **Docker Support** - Containerization for easy deployment
10. **Additional File Formats** - Word, Excel, Markdown support
11. **Export Features** - Save conversations as PDF/JSON
12. **CLI Improvements** - Better command-line interface

## Questions?

Feel free to:
- Open an issue with the `question` label
- Reach out on GitHub discussions
- Comment on existing issues

## Recognition

Contributors will be:
- Listed in the README.md
- Acknowledged in release notes
- Given credit in relevant documentation

---

**Thank you for contributing to Simple RAG System!** 🙏

Your contributions help make AI more accessible to everyone.