# Contributing to Resume Matcher

Thanks for your interest in improving Resume Matcher! This document provides guidelines for contributing.

## Development Setup

1. **Fork and Clone**
```bash
git clone https://github.com/yourusername/resume-matcher.git
cd resume-matcher
```

2. **Install Dependencies**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # or `venv\Scripts\activate` on Windows
pip install -r requirements.txt
```

3. **Run Tests**
```bash
python test_api.py
```

## Project Structure

```
resume-matcher/
├── backend/           # FastAPI backend
│   ├── main.py       # Main API application
│   ├── cli.py        # Command-line interface
│   ├── test_api.py   # API tests
│   └── requirements.txt
├── frontend/         # Web interface
│   └── index.html    # Single-page application
├── data/            # Sample data
│   └── samples.json
├── README.md
├── Dockerfile
└── docker-compose.yml
```

## Areas for Contribution

### High Priority
- [ ] PDF upload support
- [ ] Multi-resume comparison
- [ ] Cover letter generation
- [ ] ATS compatibility checker
- [ ] Resume history tracking

### Backend Improvements
- [ ] Add more sophisticated NLP models
- [ ] Implement caching for embeddings
- [ ] Add rate limiting
- [ ] Improve error handling
- [ ] Add database integration
- [ ] Batch processing support

### Frontend Enhancements
- [ ] Mobile responsiveness improvements
- [ ] Dark mode support
- [ ] Export results as PDF
- [ ] Resume editor integration
- [ ] Real-time suggestions
- [ ] Drag-and-drop file upload

### Testing
- [ ] Unit tests for backend functions
- [ ] Integration tests
- [ ] Frontend tests
- [ ] Performance benchmarks

### Documentation
- [ ] Video tutorials
- [ ] More examples
- [ ] API documentation improvements
- [ ] Deployment guides

## Coding Standards

### Python (Backend)
- Follow PEP 8
- Use type hints
- Write docstrings for functions
- Keep functions focused and small
- Add comments for complex logic

Example:
```python
def extract_keywords(text: str) -> set:
    """
    Extract important keywords from text.
    
    Args:
        text: Input text to analyze
        
    Returns:
        Set of extracted keywords
    """
    # Implementation
    pass
```

### JavaScript (Frontend)
- Use meaningful variable names
- Add comments for complex UI logic
- Keep functions pure where possible
- Use async/await for API calls

### CSS
- Use CSS variables for colors
- Keep animations smooth (60fps)
- Ensure responsive design
- Follow BEM naming convention

## Pull Request Process

1. **Create a Branch**
```bash
git checkout -b feature/your-feature-name
```

2. **Make Changes**
- Write clean, documented code
- Add tests if applicable
- Update README if needed

3. **Test Your Changes**
```bash
# Start backend
python main.py

# Run tests
python test_api.py

# Test frontend
# Open index.html in browser
```

4. **Commit**
```bash
git add .
git commit -m "feat: add feature description"
```

Use conventional commits:
- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation
- `style:` Formatting
- `refactor:` Code restructuring
- `test:` Adding tests
- `chore:` Maintenance

5. **Push and Create PR**
```bash
git push origin feature/your-feature-name
```

Then create a Pull Request on GitHub with:
- Clear title and description
- Screenshots if UI changes
- Link to related issues

## Code Review

All PRs require review before merging. Reviews check:
- Code quality and style
- Test coverage
- Documentation
- Performance implications
- Security considerations

## Questions?

Feel free to:
- Open an issue for discussion
- Join our Discord (if available)
- Email the maintainer

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing to Resume Matcher! 🎯
