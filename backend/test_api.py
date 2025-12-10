#!/usr/bin/env python3
"""
Test script for Resume Matcher API
"""

import requests
import json
from pathlib import Path

BASE_URL = "http://localhost:8000"

def load_sample_data():
    """Load sample data from JSON file"""
    data_file = Path(__file__).parent.parent / "data" / "samples.json"
    with open(data_file, 'r') as f:
        return json.load(f)

def test_health_check():
    """Test health endpoint"""
    print("Testing health check endpoint...")
    response = requests.get(f"{BASE_URL}/health")
    
    if response.status_code == 200:
        print("✅ Health check passed")
        print(f"Response: {response.json()}")
    else:
        print(f"❌ Health check failed: {response.status_code}")
    print()

def test_match(resume, job_desc, test_name):
    """Test match endpoint"""
    print(f"Testing: {test_name}")
    print("-" * 50)
    
    payload = {
        "resume": resume,
        "job_description": job_desc
    }
    
    response = requests.post(
        f"{BASE_URL}/match",
        json=payload,
        headers={"Content-Type": "application/json"}
    )
    
    if response.status_code == 200:
        result = response.json()
        print(f"✅ Overall Score: {result['overall_score']:.2%}")
        print(f"   Semantic Similarity: {result['semantic_similarity']:.2%}")
        print(f"   Keyword Match: {result['keyword_match']:.2%}")
        print(f"   Skills Match: {result['skills_match']:.2%}")
        print(f"   Experience Match: {result['experience_match']:.2%}")
        print(f"\n   Matched Keywords: {', '.join(result['matched_keywords'][:5])}")
        print(f"   Missing Keywords: {', '.join(result['missing_keywords'][:5])}")
        print(f"\n   Top Recommendation: {result['recommendations'][0] if result['recommendations'] else 'None'}")
    else:
        print(f"❌ Test failed: {response.status_code}")
        print(f"Error: {response.text}")
    
    print("\n")

def main():
    print("🎯 Resume Matcher API Test Suite")
    print("=" * 60)
    print()
    
    # Load sample data
    samples = load_sample_data()
    
    # Test health check
    test_health_check()
    
    # Test Case 1: Good match (Senior ML Engineer)
    test_match(
        samples['sample_resume'],
        samples['sample_job_description'],
        "Senior ML Engineer (Good Match)"
    )
    
    # Test Case 2: Entry level match
    test_match(
        samples['sample_resume_junior'],
        samples['sample_job_entry_level'],
        "Junior Data Scientist (Entry Level Match)"
    )
    
    # Test Case 3: Mismatched roles
    test_match(
        samples['sample_mismatched_resume'],
        samples['sample_job_backend'],
        "Frontend Dev → Backend Role (Mismatch)"
    )
    
    print("=" * 60)
    print("Test suite completed!")

if __name__ == "__main__":
    try:
        main()
    except requests.exceptions.ConnectionError:
        print("❌ Error: Could not connect to API server")
        print("Make sure the backend is running on http://localhost:8000")
    except FileNotFoundError:
        print("❌ Error: Sample data file not found")
        print("Make sure data/samples.json exists")
    except Exception as e:
        print(f"❌ Error: {e}")
