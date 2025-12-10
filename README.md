# 🎯 Resume Matcher - AI-Powered Job Application Optimizer

An intelligent resume matching system that uses semantic analysis, NLP, and LLM-powered insights to help you optimize your resume for job applications.

![Resume Matcher](https://img.shields.io/badge/Python-3.9+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## ✨ Features

### 🧠 **Multi-Factor Analysis**
- **Semantic Similarity**: Uses sentence transformers to measure deep contextual alignment
- **Keyword Matching**: Identifies critical terms and technologies
- **Skills Assessment**: Analyzes technical skills overlap
- **Experience Evaluation**: Compares years of experience and seniority level

### 🤖 **AI-Powered Insights**
- Detailed analysis using Claude API (optional)
- Actionable recommendations for resume improvement
- Identifies gaps and missing qualifications
- Suggests specific improvements

### 📊 **Comprehensive Metrics**
- Overall match score (weighted combination)
- Individual component scores
- Visual progress bars and indicators
- Color-coded results

### 💎 **Beautiful UI**
- Modern, editorial-inspired design
- Smooth animations and transitions
- Responsive layout
- Professional typography (Playfair Display + Work Sans)

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- pip
- Modern web browser

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/saicharan0810/resume-matcher
cd resume-matcher
```

2. **Install Python dependencies**
```bash
cd backend
pip install -r requirements.txt
```

3. **Start the backend server**
```bash
python main.py
```

The API will be available at `http://localhost:8000`

4. **Open the frontend**
```bash
cd ../frontend
# Open index.html in your browser
# Or use a simple HTTP server:
python -m http.server 8080
```

Then navigate to `http://localhost:8080`

## 📖 Usage

1. **Paste Your Resume**
   - Include experience, skills, education, and achievements
   - More detail = better analysis

2. **Paste Job Description**
   - Include requirements, qualifications, and responsibilities
   - Full job posting works best

3. **Click "Analyze Match"**
   - Wait for analysis (usually 2-5 seconds)
   - Review comprehensive results

4. **Review Results**
   - Overall match score
   - Individual metrics (semantic, keywords, skills, experience)
   - Matched vs missing keywords
   - Actionable recommendations
   - AI-powered detailed analysis

## 🏗️ Architecture

```
resume-matcher/
├── backend/
│   ├── main.py              # FastAPI application
│   └── requirements.txt     # Python dependencies
├── frontend/
│   └── index.html          # Single-page application
├── data/                   # Sample resumes/JDs (optional)
└── README.md
```

### Backend Architecture

**FastAPI Server** (`main.py`)
- RESTful API with CORS support
- Sentence transformers for embeddings
- Multi-factor scoring algorithm
- Optional Claude API integration

**Key Components:**
1. **Semantic Analysis**: Uses `all-MiniLM-L6-v2` model for embeddings
2. **Keyword Extraction**: Regex patterns for tech skills, experience, education
3. **Skills Matching**: Technical skills categorization
4. **Experience Parsing**: Years of experience extraction
5. **AI Analysis**: Claude API for qualitative insights (optional)

### Frontend Architecture

**Single-Page Application**
- Vanilla JavaScript (no framework dependencies)
- Responsive CSS with animations
- Fetch API for backend communication
- Real-time results rendering

## 📊 Scoring Algorithm

**Overall Score = Weighted Average:**
- Semantic Similarity: 35%
- Keyword Match: 25%
- Skills Match: 25%
- Experience Match: 15%

**Score Interpretation:**
- 80-100%: Excellent match ✅
- 65-79%: Good match 👍
- 50-64%: Fair match ⚠️
- <50%: Poor match ❌

## 🔧 API Reference

### POST `/match`

Analyze resume against job description.

**Request Body:**
```json
{
  "resume": "string",
  "job_description": "string"
}
```

**Response:**
```json
{
  "overall_score": 0.85,
  "semantic_similarity": 0.82,
  "keyword_match": 0.75,
  "skills_match": 0.90,
  "experience_match": 1.0,
  "matched_keywords": ["python", "pytorch", "aws"],
  "missing_keywords": ["kubernetes", "docker"],
  "recommendations": [
    "Add these key terms...",
    "Highlight leadership experience..."
  ],
  "detailed_analysis": "AI-generated analysis..."
}
```

### GET `/health`

Health check endpoint.

**Response:**
```json
{
  "status": "healthy",
  "model": "all-MiniLM-L6-v2"
}
```

## 🎨 Customization

### Backend Customization

**Adjust Score Weights** (in `main.py`):
```python
overall_score = (
    semantic_sim * 0.35 +      # Adjust these weights
    keyword_result['score'] * 0.25 +
    skills_match * 0.25 +
    experience_match * 0.15
)
```

**Add Custom Keywords**:
```python
tech_patterns = [
    r'\b(?:your|custom|keywords)\b',
    # Add more patterns
]
```

**Change Embedding Model**:
```python
model = SentenceTransformer('your-preferred-model')
# Options: all-mpnet-base-v2, all-MiniLM-L6-v2, etc.
```

### Frontend Customization

**Change Color Scheme** (in `index.html` CSS):
```css
:root {
    --navy: #0f172a;
    --sage: #84a98c;
    --coral: #ff6b6b;
    /* Modify these colors */
}
```

**Adjust Animations**:
```css
@keyframes fadeInUp {
    /* Customize animation */
}
```

## 🚀 Advanced Features

### 1. Enable Claude API Integration

For enhanced AI analysis, add Claude API key:

```python
# In main.py, the API call automatically uses Claude
# No API key needed when running on claude.ai
```

### 2. Batch Processing

Process multiple resumes:

```python
async def batch_match(resumes: List[str], job_desc: str):
    results = []
    for resume in resumes:
        result = await match_resume(
            MatchRequest(resume=resume, job_description=job_desc)
        )
        results.append(result)
    return results
```

### 3. Resume Storage

Add database integration:

```python
from sqlalchemy import create_engine
# Store resumes and results
# Track improvements over time
```

## 🧪 Testing

### Sample Data

Use the `loadSampleData()` function in the frontend for quick testing:

```javascript
// Uncomment in index.html
loadSampleData();
```

### API Testing

```bash
curl -X POST http://localhost:8000/match \
  -H "Content-Type: application/json" \
  -d '{
    "resume": "Your resume text...",
    "job_description": "Job description text..."
  }'
```

## 📈 Future Enhancements

- [ ] Multi-resume comparison
- [ ] Historical tracking & analytics
- [ ] PDF upload support
- [ ] Job board integrations
- [ ] ATS compatibility checker
- [ ] Cover letter generator
- [ ] LinkedIn profile optimizer
- [ ] Mobile app version

## 🤝 Contributing

Contributions welcome! Areas to improve:
- Additional NLP models
- More sophisticated keyword extraction
- Industry-specific optimizations
- UI/UX enhancements
- Performance optimizations

## 📝 License

MIT License - feel free to use this project for personal or commercial purposes.

## 🙏 Acknowledgments

- **Sentence Transformers**: For semantic similarity
- **FastAPI**: For the excellent API framework
- **Claude API**: For AI-powered analysis
- **Google Fonts**: Playfair Display & Work Sans

## 📧 Contact

Created by Sai - Feel free to reach out!

---

**⭐ Star this repo if you find it helpful!**

Made with ❤️ for job seekers everywhere
