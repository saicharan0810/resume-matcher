from fastapi import FastAPI, HTTPException, UploadFile, File, Form, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sentence_transformers import SentenceTransformer
import numpy as np
from typing import List, Dict, Optional, Any
import re
import io
from pypdf import PdfReader
from docx import Document
try:
    from . import tracker, database
except ImportError:
    import tracker
    import database

# Initialize database
database.init_db()

app = FastAPI(title="Resume Matcher API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve static files (Frontend)
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os

# Create absolute path to frontend directory
# Assuming main.py is in backend/ and frontend/ is sibling to backend/
current_dir = os.path.dirname(os.path.abspath(__file__))
frontend_dir = os.path.join(os.path.dirname(current_dir), "frontend")

# Mount static directory
app.mount("/static", StaticFiles(directory=frontend_dir), name="static")

@app.get("/")
async def read_index():
    return FileResponse(os.path.join(frontend_dir, "index.html"))

# Include Tracker Router
app.include_router(tracker.router)

# Load model lazily or on startup to avoid global scope issues? 
# For now, keep as global but handle errors if model download fails.
try:
    model = SentenceTransformer('all-MiniLM-L6-v2')
except Exception as e:
    print(f"Warning: Model failed to load: {e}")
    model = None

class MatchRequest(BaseModel):
    resume: str
    job_description: str

class DensityMetric(BaseModel):
    keyword: str
    count: int
    density: float

class MatchResponse(BaseModel):
    overall_score: float
    semantic_similarity: float
    keyword_match: float
    skills_match: float
    experience_match: float
    matched_keywords: List[str]
    missing_keywords: List[str]
    recommendations: List[str]
    detailed_analysis: str
    ats_check: Optional[Dict] = None
    keyword_density: Optional[Dict[str, List[DensityMetric]]] = None 
    gap_analysis: List[str] = [] 

class ATSCheckResponse(BaseModel):
    ats_score: float
    issues: List[str]
    recommendations: List[str]
    is_ats_friendly: bool

# ---- Extraction Functions ----

def extract_text_from_pdf(file_bytes):
    """Extract text from PDF with better error handling"""
    try:
        reader = PdfReader(io.BytesIO(file_bytes))
        text = "\n".join([page.extract_text() for page in reader.pages if page.extract_text()])
        return text.strip()
    except Exception as e:
        print(f"PDF extraction error: {e}")
        return ""

def extract_text_from_docx(file_bytes):
    """Extract text from DOCX with better formatting preservation"""
    try:
        doc = Document(io.BytesIO(file_bytes))
        full_text = []
        for para in doc.paragraphs:
            if para.text.strip():
                full_text.append(para.text)
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    if cell.text.strip():
                        full_text.append(cell.text)
        return "\n".join(full_text)
    except Exception as e:
        print(f"DOCX extraction error: {e}")
        return ""

# ---- Analysis Logic ----

def calculate_density(text: str, keywords: set) -> List[DensityMetric]:
    """Calculate keyword density for specific keywords"""
    metrics = []
    text_lower = text.lower()
    word_count = len(text_lower.split())
    if word_count == 0:
        return metrics
    
    for kw in keywords:
        count = text_lower.count(kw.lower())
        if count > 0:
            density = (count / word_count) * 100
            metrics.append(DensityMetric(keyword=kw, count=count, density=round(density, 2)))
    
    return sorted(metrics, key=lambda x: x.count, reverse=True)

def extract_keywords(text: str) -> set:
    """Extract keywords with better pattern matching"""
    text_lower = text.lower()
    
    tech_patterns = [
        r'\b(?:python|java|javascript|typescript|go|rust|c\+\+|c#|scala|ruby)\b',
        r'\b(?:react|angular|vue|node\.js|django|flask|fastapi|spring|express)\b',
        r'\b(?:aws|azure|gcp|kubernetes|docker|terraform|jenkins|linux|bash)\b',
        r'\b(?:sql|nosql|mongodb|postgresql|mysql|redis|elasticsearch|dynamodb)\b',
        r'\b(?:machine learning|ml|deep learning|ai|nlp|computer vision)\b',
        r'\b(?:pytorch|tensorflow|scikit-learn|huggingface|transformers|pandas|numpy)\b',
        r'\b(?:git|ci/cd|github|gitlab|devops|agile|scrum)\b',
        r'\b(?:spark|hadoop|airflow|kafka|etl|big data)\b',
    ]
    
    keywords = set()
    for pattern in tech_patterns:
        matches = re.findall(pattern, text_lower)
        keywords.update(set(matches)) # Use set to deduplicate checks
    
    return keywords

def extract_skills(text: str) -> set:
    """Extract technical skills"""
    text_lower = text.lower()
    # Simplified for brevity, same logic as before but cleaner
    skill_categories = {
        'data': ['pandas', 'numpy', 'scipy', 'sklearn', 'pytorch', 'tensorflow', 'spark', 'kafka']
    }
    
    found_skills = set()
    # ... (existing skill extraction logic if any, or placeholder)
    for category, skills in skill_categories.items():
        for skill in skills:
            if skill in text_lower:
                found_skills.add(skill)
    return found_skills

def analyze_gaps(resume_text: str, job_desc_text: str) -> List[str]:
    """Identify key sentences in JD that are missing from Resume using vector similarity"""
    if model is None:
        return []

    # Split into sentences (simple regex)
    def split_sentences(text):
        # Split on . ? ! followed by space or newline
        return [s.strip() for s in re.split(r'(?<!\w\.\w.)(?<![A-Z][a-z]\.)(?<=\.|\?)\s', text) if len(s.strip()) > 20]

    resume_sentences = split_sentences(resume_text)
    jd_sentences = split_sentences(job_desc_text)

    if not resume_sentences or not jd_sentences:
        return []

    # Encode
    try:
        resume_embeddings = model.encode(resume_sentences)
        jd_embeddings = model.encode(jd_sentences)
    except Exception as e:
        print(f"Embedding error: {e}")
        return []

    # Find gaps
    gaps = []
    # Compute similarity for each JD sentence against all Resume sentences
    # using simple dot product (vectors are usually normalized in sentence-transformers? assume yes for cosine sim)
    from sentence_transformers.util import cos_sim
    
    similarities = cos_sim(jd_embeddings, resume_embeddings) # Shape: (num_jd, num_resume)
    
    for i, jd_sent in enumerate(jd_sentences):
        # Max similarity for this JD sentence
        max_sim = float(similarities[i].max())
        
        # Threshold: if max similarity < 0.45, it means this concept is likely missing
        # Also filter out generic header-like sentences if possible
        if max_sim < 0.45:
            gaps.append(jd_sent)
            
    # Return top 5 most distinct gaps (lowest max_sim could be better but order is preserved)
    return gaps[:5]
    for _, skills in skill_categories.items():
        for skill in skills:
            if re.search(r'\b' + re.escape(skill) + r'\b', text_lower):
                found_skills.add(skill)
    return found_skills

def calculate_semantic_similarity(text1: str, text2: str) -> float:
    if not text1 or not text2 or model is None:
        return 0.0
    try:
        embeddings = model.encode([text1, text2])
        similarity = np.dot(embeddings[0], embeddings[1]) / (
            np.linalg.norm(embeddings[0]) * np.linalg.norm(embeddings[1])
        )
        return float(similarity)
    except Exception as e:
        print(f"Similarity error: {e}")
        return 0.0

def calculate_keyword_match(resume: str, job_desc: str) -> Dict:
    resume_keywords = extract_keywords(resume)
    job_keywords = extract_keywords(job_desc)
    
    if not job_keywords:
        return {'score': 1.0, 'matched': [], 'missing': []}
    
    matched = resume_keywords.intersection(job_keywords)
    missing = job_keywords - resume_keywords
    score = len(matched) / len(job_keywords)
    
    return {
        'score': score,
        'matched': sorted(list(matched)),
        'missing': sorted(list(missing)),
        'resume_kws': resume_keywords,
        'job_kws': job_keywords
    }

def extract_experience_years(text: str) -> int:
    pattern = r'(\d+)\+?\s*(?:years?|yrs?)'
    matches = re.findall(pattern, text.lower())
    if matches:
        return max([int(m) for m in matches])
    return 0

def check_ats_compatibility(resume: str) -> ATSCheckResponse:
    issues = []
    recommendations = []
    
    if len(resume) < 50:
        return ATSCheckResponse(ats_score=0, issues=["Too short"], recommendations=["Add content"], is_ats_friendly=False)

    # 1. Contact Info Checks
    if "@" not in resume:
        issues.append("CRITICAL: No email found")
    
    # Phone number (simple regex for various formats)
    phone_pattern = r'(\+\d{1,3}[-.]?)?\(?\d{3}\)?[-.]?\d{3}[-.]?\d{4}'
    if not re.search(phone_pattern, resume):
        issues.append("Missing phone number")

    # LinkedIn/Portfolio
    if "linkedin.com" not in resume.lower() and "github.com" not in resume.lower():
        issues.append("No LinkedIn or GitHub profile link found")

    # 2. Section Checks
    sections = ["experience", "education", "skills", "projects"]
    missing_sections = [s for s in sections if s not in resume.lower()]
    if missing_sections:
        issues.append(f"Missing sections: {', '.join(missing_sections)}")

    # 3. Formatting/Length
    word_count = len(resume.split())
    if word_count > 1000:
        issues.append(f"Resume is too long ({word_count} words). Aim for 400-800.")
    elif word_count < 200:
        issues.append(f"Resume is too short ({word_count} words). Add more detail.")
    
    # Calculate Score
    # Start at 100, deduct points for issues
    score = 100
    if "CRITICAL" in str(issues): score -= 40
    score -= (len(issues) * 10)
    
    ats_score = max(0, score)
    
    return ATSCheckResponse(
        ats_score=ats_score,
        issues=issues if issues else ["No major issues found. Good job!"],
        recommendations=recommendations,
        is_ats_friendly=ats_score > 70
    )

def get_ai_analysis(scores: Dict) -> str:
    overall = scores['overall_score']
    if overall >= 0.8:
        return "Strong match! Your profile aligns well."
    elif overall >= 0.6:
        return "Good match. Focus on missing skills."
    else:
        return "Low match. Customize your resume significantly."

async def process_match(resume_text: str, job_description: str, include_ats: bool = True) -> MatchResponse:
    if not resume_text or len(resume_text) < 50:
        raise HTTPException(400, "Resume too short")

    semantic_sim = calculate_semantic_similarity(resume_text, job_description)
    kw_result = calculate_keyword_match(resume_text, job_description)
    
    # Skills match (simplified)
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)
    skills_match_score = len(resume_skills.intersection(job_skills)) / len(job_skills) if job_skills else 1.0

    # Experience match
    res_exp = extract_experience_years(resume_text)
    job_exp = extract_experience_years(job_description)
    exp_match = 1.0 if (job_exp == 0 or res_exp >= job_exp) else (res_exp / job_exp)

    overall_score = (semantic_sim * 0.35) + (kw_result['score'] * 0.25) + (skills_match_score * 0.25) + (exp_match * 0.15)
    
    # Density Analysis
    all_relevant_kws = kw_result['job_kws'].union(kw_result['resume_kws'])
    resume_density = calculate_density(resume_text, all_relevant_kws)
    job_density = calculate_density(job_description, all_relevant_kws)

    # Gap Analysis
    gaps = analyze_gaps(resume_text, job_description)

    # Simplified recommendations
    recs = []
    if kw_result['missing']:
        recs.append(f"Add missing keywords: {', '.join(kw_result['missing'][:5])}")
    
    ats_result = None
    if include_ats:
        ats = check_ats_compatibility(resume_text)
        ats_result = ats.model_dump()

    return MatchResponse(
        overall_score=overall_score,
        semantic_similarity=semantic_sim,
        keyword_match=kw_result['score'],
        skills_match=skills_match_score,
        experience_match=exp_match,
        matched_keywords=kw_result['matched'],
        missing_keywords=kw_result['missing'],
        recommendations=recs,
        detailed_analysis=get_ai_analysis({'overall_score': overall_score}),
        ats_check=ats_result,
        keyword_density={
            "resume": resume_density,
            "job": job_density
        },
        gap_analysis=gaps
    )

@app.post("/match", response_model=MatchResponse)
async def match_resume(request: MatchRequest):
    return await process_match(request.resume, request.job_description)

@app.post("/match-file", response_model=MatchResponse)
async def match_resume_file(resume_file: UploadFile = File(...), job_description: str = Form(...)):
    content = await resume_file.read()
    filename = resume_file.filename.lower()
    
    if filename.endswith('.pdf'):
        text = extract_text_from_pdf(content)
    elif filename.endswith(('.docx', '.doc')):
        text = extract_text_from_docx(content)
    else:
        text = content.decode('utf-8')
        
    return await process_match(text, job_description)

@app.post("/compare")
async def compare_resumes(resumes: List[UploadFile] = File(...), job_description: str = Form(...)):
    """Compare multiple resumes against one description"""
    results = []
    best_score = -1
    best_filename = ""
    
    for file in resumes:
        try:
            content = await file.read()
            filename = file.filename.lower()
            if filename.endswith('.pdf'):
                text = extract_text_from_pdf(content)
            elif filename.endswith(('.docx', '.doc')):
                text = extract_text_from_docx(content)
            else:
                text = content.decode('utf-8')
            
            match_res = await process_match(text, job_description)
            
            # Simple strength finder
            strengths = []
            if match_res.semantic_similarity > 0.7: strengths.append("Strong Content")
            if match_res.keyword_match > 0.8: strengths.append("High Keyword Match")
            
            results.append({
                "filename": file.filename,
                "score": match_res.overall_score,
                "ats_score": match_res.ats_check['ats_score'] if match_res.ats_check else 0,
                "strengths": strengths if strengths else ["Good Potential"]
            })
            
            if match_res.overall_score > best_score:
                best_score = match_res.overall_score
                best_filename = file.filename
                
        except Exception as e:
            print(f"Error processing {file.filename}: {e}")
            results.append({"filename": file.filename, "score": 0, "error": str(e)})

    # Sort by score
    results.sort(key=lambda x: x.get('score', 0), reverse=True)
    
    return {
        "all_results": results,
        "recommendation": f"The best match is {best_filename} with a score of {int(best_score*100)}%."
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "version": "2.1"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)