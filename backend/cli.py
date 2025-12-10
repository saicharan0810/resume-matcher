#!/usr/bin/env python3
"""
Resume Matcher CLI Tool
Usage: python cli.py <resume_file> <job_desc_file>
"""

import sys
import argparse
from pathlib import Path
import requests
from termcolor import colored
import textwrap

BASE_URL = "http://localhost:8000"

def load_file(filepath):
    """Load text from file"""
    path = Path(filepath)
    if not path.exists():
        print(colored(f"❌ Error: File not found: {filepath}", "red"))
        sys.exit(1)
    
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()

def print_header(text):
    """Print formatted header"""
    print()
    print(colored("=" * 70, "cyan"))
    print(colored(text.center(70), "cyan", attrs=["bold"]))
    print(colored("=" * 70, "cyan"))
    print()

def print_score(label, score, width=50):
    """Print score with progress bar"""
    percentage = int(score * 100)
    
    # Color based on score
    if percentage >= 80:
        color = "green"
    elif percentage >= 65:
        color = "yellow"
    elif percentage >= 50:
        color = "magenta"
    else:
        color = "red"
    
    # Progress bar
    filled = int(width * score)
    bar = "█" * filled + "░" * (width - filled)
    
    print(f"{label:.<25} {percentage:>3}% [{colored(bar, color)}]")

def print_keywords(matched, missing):
    """Print keyword analysis"""
    if matched:
        print(colored("\n✅ Matched Keywords:", "green", attrs=["bold"]))
        wrapped = textwrap.fill(", ".join(matched), width=70)
        print(colored(wrapped, "green"))
    
    if missing:
        print(colored("\n⚠️  Missing Keywords:", "yellow", attrs=["bold"]))
        wrapped = textwrap.fill(", ".join(missing), width=70)
        print(colored(wrapped, "yellow"))

def print_recommendations(recommendations):
    """Print recommendations"""
    print(colored("\n💡 Recommendations:", "cyan", attrs=["bold"]))
    for i, rec in enumerate(recommendations, 1):
        wrapped = textwrap.fill(rec, width=65, initial_indent="   ", subsequent_indent="   ")
        print(f"{i}. {wrapped[3:]}")

def analyze_resume(resume_path, job_desc_path):
    """Analyze resume against job description"""
    print_header("🎯 RESUME MATCHER - AI Analysis")
    
    print("Loading files...")
    resume = load_file(resume_path)
    job_desc = load_file(job_desc_path)
    
    print("Analyzing match...\n")
    
    try:
        response = requests.post(
            f"{BASE_URL}/match",
            json={
                "resume": resume,
                "job_description": job_desc
            },
            timeout=30
        )
        
        if response.status_code != 200:
            print(colored(f"❌ Error: {response.status_code}", "red"))
            print(response.text)
            sys.exit(1)
        
        result = response.json()
        
        # Overall score
        overall = result['overall_score']
        percentage = int(overall * 100)
        
        if percentage >= 80:
            status = colored("EXCELLENT MATCH! 🎉", "green", attrs=["bold"])
        elif percentage >= 65:
            status = colored("GOOD MATCH 👍", "yellow", attrs=["bold"])
        elif percentage >= 50:
            status = colored("FAIR MATCH ⚠️", "magenta", attrs=["bold"])
        else:
            status = colored("POOR MATCH ❌", "red", attrs=["bold"])
        
        print(colored(f"Overall Match Score: {percentage}%", attrs=["bold"]))
        print(status)
        print()
        
        # Detailed metrics
        print(colored("Detailed Metrics:", attrs=["bold"]))
        print_score("Semantic Similarity", result['semantic_similarity'])
        print_score("Keyword Match", result['keyword_match'])
        print_score("Skills Match", result['skills_match'])
        print_score("Experience Match", result['experience_match'])
        
        # Keywords
        print_keywords(result['matched_keywords'], result['missing_keywords'])
        
        # Recommendations
        if result['recommendations']:
            print_recommendations(result['recommendations'])
        
        # AI Analysis
        if result['detailed_analysis']:
            print(colored("\n🤖 AI Analysis:", "blue", attrs=["bold"]))
            wrapped = textwrap.fill(result['detailed_analysis'], width=70)
            print(colored(wrapped, "blue"))
        
        print_header("Analysis Complete")
        
    except requests.exceptions.ConnectionError:
        print(colored("❌ Error: Could not connect to API server", "red"))
        print("Make sure the backend is running on http://localhost:8000")
        sys.exit(1)
    except Exception as e:
        print(colored(f"❌ Error: {e}", "red"))
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(
        description="Resume Matcher - Analyze resume fit for job descriptions",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=textwrap.dedent("""
        Examples:
          python cli.py resume.txt job_description.txt
          python cli.py ~/Documents/my_resume.txt job.txt
        
        The tool will analyze your resume against the job description and provide:
        - Overall match score
        - Detailed metrics breakdown
        - Matched and missing keywords
        - Actionable recommendations
        - AI-powered analysis
        """)
    )
    
    parser.add_argument(
        "resume",
        help="Path to your resume file (txt format)"
    )
    
    parser.add_argument(
        "job_description",
        help="Path to job description file (txt format)"
    )
    
    args = parser.parse_args()
    
    analyze_resume(args.resume, args.job_description)

if __name__ == "__main__":
    # Check if termcolor is installed
    try:
        import termcolor
    except ImportError:
        print("Installing required package: termcolor")
        import subprocess
        subprocess.check_call([sys.executable, "-m", "pip", "install", "termcolor"])
        import termcolor
    
    main()
