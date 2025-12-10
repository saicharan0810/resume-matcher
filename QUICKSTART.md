# 🚀 Resume Matcher - Quick Start Guide

Get up and running in 5 minutes!

## 🎯 What is This?

Resume Matcher is an AI-powered tool that analyzes how well your resume matches a job description. It provides:
- **Overall match score** (0-100%)
- **Detailed metrics** (semantic similarity, keywords, skills, experience)
- **Missing keywords** you should add
- **Actionable recommendations** to improve your resume
- **AI-powered insights** using Claude

## ⚡ Fastest Setup (3 Steps)

### 1. Install Dependencies
```bash
cd backend
pip install -r requirements.txt
```

This installs:
- FastAPI (web framework)
- Sentence Transformers (semantic analysis)
- Other ML libraries

### 2. Start Backend
```bash
python main.py
```

Server starts at `http://localhost:8000`

### 3. Open Frontend
```bash
cd ../frontend
# Just open index.html in your browser
# Or run: python -m http.server 8080
```

That's it! Navigate to the frontend and start analyzing.

## 📝 How to Use

1. **Paste Your Resume** (left side)
   - Include all relevant experience, skills, education
   - More detail = better analysis

2. **Paste Job Description** (right side)
   - Copy the full job posting
   - Include requirements and qualifications

3. **Click "Analyze Match"**
   - Wait 2-5 seconds for analysis
   - Review comprehensive results

## 📊 Understanding Results

### Overall Score
- **80-100%**: Excellent match! Apply with confidence ✅
- **65-79%**: Good match, minor tweaks needed 👍
- **50-64%**: Fair match, consider tailoring resume ⚠️
- **<50%**: Poor match, significant changes needed ❌

### Metrics Breakdown

**Semantic Similarity (35% weight)**
- Measures contextual alignment using AI
- Higher = better conceptual match

**Keyword Match (25% weight)**
- Checks for specific terms and technologies
- Add missing keywords to improve

**Skills Match (25% weight)**
- Technical skills overlap
- Focus on required skills

**Experience Match (15% weight)**
- Years of experience comparison
- Seniority level alignment

### Recommendations
Follow these actionable tips to improve your score!

## 🛠️ Alternative Ways to Use

### Option 1: Web Interface (Easiest)
Just open `frontend/index.html` in your browser

### Option 2: CLI Tool (Power Users)
```bash
cd backend
python cli.py my_resume.txt job_description.txt
```

Beautiful colored output in your terminal!

### Option 3: API Direct (Developers)
```bash
curl -X POST http://localhost:8000/match \
  -H "Content-Type: application/json" \
  -d '{
    "resume": "your resume text...",
    "job_description": "job desc text..."
  }'
```

### Option 4: Docker (Production)
```bash
docker-compose up
```

Everything runs in containers!

## 🧪 Testing

### Quick Test
```bash
cd backend
python test_api.py
```

Runs multiple test cases with sample data.

### Sample Data
Load samples from `data/samples.json`:
- Senior ML Engineer (good match)
- Junior Data Scientist (entry level)
- Frontend → Backend (mismatch)

## 💡 Pro Tips

### For Best Results:
1. **Use Full Resumes**: More content = better analysis
2. **Include Numbers**: "Reduced latency by 40%" is better than "Improved performance"
3. **Match Keywords**: Pay attention to missing keywords
4. **Iterate**: Test multiple versions of your resume
5. **Context Matters**: Same resume may score differently for different roles

### Common Issues:

**"Cannot connect to server"**
- Make sure backend is running on port 8000
- Check firewall settings

**"Low score but I'm qualified"**
- Add more specific keywords from job description
- Quantify your achievements
- Emphasize relevant experience

**"Takes too long"**
- First run downloads ML model (~80MB)
- Subsequent runs are much faster
- Consider using Docker for consistent performance

## 🎨 Customization

### Change Score Weights
Edit `backend/main.py`:
```python
overall_score = (
    semantic_sim * 0.35 +      # Adjust these
    keyword_result['score'] * 0.25 +
    skills_match * 0.25 +
    experience_match * 0.15
)
```

### Add Custom Keywords
Add to `tech_patterns` in `extract_keywords()`:
```python
tech_patterns = [
    r'\b(?:your|custom|keywords)\b',
]
```

### Modify UI Colors
Edit CSS variables in `frontend/index.html`:
```css
:root {
    --navy: #0f172a;
    --sage: #84a98c;
    /* Change these colors */
}
```

## 📚 Next Steps

1. **Read Full README**: `README.md` has comprehensive documentation
2. **Check Examples**: `data/samples.json` has test cases
3. **Contribute**: See `CONTRIBUTING.md` for guidelines
4. **Deploy**: Use Docker for production deployment

## 🆘 Need Help?

- **API Issues**: Check `http://localhost:8000/health`
- **Frontend Issues**: Check browser console (F12)
- **General**: Open an issue on GitHub

## 🎓 Learning Resources

Want to understand how it works?

- **Semantic Similarity**: Uses sentence-transformers library
- **NLP Concepts**: Keyword extraction with regex patterns
- **FastAPI**: Modern Python web framework
- **React Basics**: (if you want to enhance the UI)

## 📈 Advanced Usage

### Batch Processing
Process multiple resumes:
```python
# Add to backend/main.py
@app.post("/batch-match")
async def batch_match(resumes: List[str], job_desc: str):
    results = []
    for resume in resumes:
        result = await match_resume(
            MatchRequest(resume=resume, job_description=job_desc)
        )
        results.append(result)
    return results
```

### History Tracking
Store results in database to track improvements over time.

### Integration
Embed in your job application workflow.

---

**Ready to optimize your job search? Let's go! 🚀**

Questions? Check the full README or open an issue.
