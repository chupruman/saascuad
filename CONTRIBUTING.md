# Contributing to SaaSCUAD

Thank you for your interest in contributing to SaaSCUAD! This document provides guidelines for contributing to the project.

## 🎯 Ways to Contribute

### 1. Submit Contracts
The most valuable contribution is sharing anonymized SaaS contracts.

**Requirements:**
- Remove ALL company-identifying information
- Remove employee names, addresses, emails
- Remove any personally identifiable information (PII)
- Keep pricing and terms intact

**How to submit:**
1. Anonymize the contract
2. Email to: submissions@saascuad.org
3. Include: Vendor name, approximate date, your anonymization notes

### 2. Annotate Contracts
Help us label pricing data in contracts.

**Requirements:**
- Procurement or contract management experience preferred
- Attention to detail
- Ability to commit 2-5 hours per week

**Process:**
1. Complete 2-hour training
2. Annotate contracts using our tool
3. Get paid $25-50 per contract (depending on complexity)

**Sign up:** annotator@saascuad.org

### 3. Code Contributions

#### Getting Started
```bash
# Fork the repository
git clone https://github.com/YOUR_USERNAME/saascuad.git
cd saascuad

# Create a branch
git checkout -b feature/your-feature-name

# Make your changes
# ... 

# Commit with clear messages
git commit -m "Add: brief description of changes"

# Push to your fork
git push origin feature/your-feature-name

# Open a Pull Request
```

#### Code Style
- **Python**: Follow PEP 8
- **JavaScript/React**: Use ESLint + Prettier
- **Commits**: Use conventional commits (feat:, fix:, docs:, etc.)

#### Testing
- Add tests for new features
- Ensure all tests pass before submitting PR
- Run: `pytest tests/`

### 4. Documentation
Help improve our documentation!

**Areas needing help:**
- Annotation guide improvements
- API documentation
- Tutorial videos
- Translation to other languages

### 5. Bug Reports
Found a bug? Please report it!

**Use GitHub Issues:**
1. Check if issue already exists
2. Provide clear title and description
3. Include steps to reproduce
4. Share screenshots if applicable
5. Mention your OS and Python/Node version

**Template:**
```
## Bug Description
[Clear description of the bug]

## Steps to Reproduce
1. Go to '...'
2. Click on '...'
3. See error

## Expected Behavior
[What should happen]

## Actual Behavior
[What actually happens]

## Environment
- OS: [e.g., macOS 12.0]
- Python: [e.g., 3.9.6]
- Node: [e.g., 18.0.0]
```

### 6. Feature Requests
Have an idea? We'd love to hear it!

**Guidelines:**
- Check existing feature requests first
- Explain the problem you're trying to solve
- Describe your proposed solution
- Consider alternative solutions

## 🤝 Pull Request Process

1. **Ensure your PR addresses an existing issue** or create one first
2. **Update documentation** if you're changing functionality
3. **Add tests** for new features
4. **Keep PRs focused** - one feature/fix per PR
5. **Write clear commit messages**
6. **Be responsive** to feedback

### PR Template
```
## Description
[Brief description of changes]

## Related Issue
Closes #[issue number]

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Performance improvement

## Testing
- [ ] I have added tests
- [ ] All tests pass locally

## Checklist
- [ ] Code follows project style guidelines
- [ ] Documentation updated
- [ ] No breaking changes (or documented)
```

## 📋 Priority Areas

We especially need help with:

1. **PDF Parsing** - Improving contract text extraction
2. **ML Models** - Training pricing extraction models
3. **API Development** - Building the REST API
4. **Frontend** - Improving annotation tool UX
5. **Data Collection** - More FOIA requests, more contracts

## 🎓 Research Collaboration

Academic researchers interested in:
- Legal NLP
- Contract understanding
- Pricing analysis
- Procurement transparency

**Contact:** research@saascuad.org

**We offer:**
- Access to full dataset
- Co-authorship opportunities
- Conference presentation support

## ⚖️ Legal & Ethics

### Privacy
- NEVER share contracts with PII
- Double-check anonymization
- When in doubt, redact

### Copyright
- Only share contracts you have rights to
- Government contracts are usually public domain
- Corporate contracts require permission

### Data Use
- All data must be legally obtained
- Respect NDAs and confidentiality agreements
- Educational/research use only

## 🏆 Recognition

Contributors are recognized in:
- README.md contributors section
- Annual report
- Academic publications (if applicable)
- Project website

## 💬 Communication

- **GitHub Issues**: Bug reports, feature requests
- **Discord**: [discord.gg/saascuad](#) - General discussion
- **Email**: hello@saascuad.org - General inquiries

## 📝 Code of Conduct

### Our Pledge
We are committed to providing a welcoming and inclusive environment.

### Our Standards
- Be respectful and inclusive
- Accept constructive criticism
- Focus on what's best for the community
- Show empathy towards others

### Unacceptable Behavior
- Harassment or discrimination
- Trolling or insulting comments
- Publishing others' private information
- Other unprofessional conduct

### Enforcement
Violations may result in:
1. Warning
2. Temporary ban
3. Permanent ban

Report issues to: conduct@saascuad.org

## 🙏 Thank You!

Every contribution, no matter how small, helps make SaaS pricing more transparent.

**Questions?** Email: hello@saascuad.org
