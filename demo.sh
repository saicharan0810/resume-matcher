#!/bin/bash
# Resume Matcher - Interactive Demo Script

echo "════════════════════════════════════════════════════════════════"
echo "           🎯 RESUME MATCHER - INTERACTIVE DEMO                "
echo "════════════════════════════════════════════════════════════════"
echo ""
echo "This demo will show you all the ways to use Resume Matcher!"
echo ""

# Check if backend is running
echo "📡 Checking if backend is running..."
if curl -s http://localhost:8000/health > /dev/null 2>&1; then
    echo "✅ Backend is running!"
else
    echo "❌ Backend is not running. Let me start it for you..."
    echo ""
    echo "Starting backend in background..."
    cd backend
    python main.py > /tmp/resume-matcher.log 2>&1 &
    BACKEND_PID=$!
    echo "Backend PID: $BACKEND_PID"
    cd ..
    
    echo "Waiting for backend to start..."
    for i in {1..10}; do
        sleep 1
        if curl -s http://localhost:8000/health > /dev/null 2>&1; then
            echo "✅ Backend is now running!"
            break
        fi
        echo -n "."
    done
    echo ""
fi

echo ""
echo "════════════════════════════════════════════════════════════════"
echo "                    DEMO OPTIONS                                 "
echo "════════════════════════════════════════════════════════════════"
echo ""
echo "1. 🌐 Web Interface Demo"
echo "2. 💻 CLI Tool Demo"
echo "3. 🔌 API Demo (curl)"
echo "4. 🧪 Run Test Suite"
echo "5. 📊 Show Project Stats"
echo "6. 🚀 Quick Resume Analysis (using samples)"
echo "7. 📚 View Documentation"
echo "8. 🐳 Docker Demo"
echo "9. 🎨 UI Feature Tour"
echo "0. Exit"
echo ""
read -p "Choose an option (0-9): " choice

case $choice in
    1)
        echo ""
        echo "═══════════════════════════════════════════════════════════"
        echo "                  🌐 WEB INTERFACE DEMO                    "
        echo "═══════════════════════════════════════════════════════════"
        echo ""
        echo "Opening web interface in your default browser..."
        echo ""
        echo "Features to try:"
        echo "  1. Paste resume and job description"
        echo "  2. Click 'Analyze Match'"
        echo "  3. Review overall score and metrics"
        echo "  4. Check matched vs missing keywords"
        echo "  5. Read actionable recommendations"
        echo "  6. See AI-powered analysis"
        echo ""
        echo "The interface features:"
        echo "  • Beautiful editorial design"
        echo "  • Smooth animations"
        echo "  • Real-time analysis"
        echo "  • Color-coded results"
        echo ""
        
        # Start simple HTTP server if not running
        cd frontend
        python -m http.server 8080 > /dev/null 2>&1 &
        SERVER_PID=$!
        sleep 2
        
        # Try to open browser
        if command -v xdg-open > /dev/null; then
            xdg-open http://localhost:8080
        elif command -v open > /dev/null; then
            open http://localhost:8080
        else
            echo "Navigate to: http://localhost:8080"
        fi
        
        echo ""
        echo "Press Enter when done..."
        read
        kill $SERVER_PID 2>/dev/null
        cd ..
        ;;
        
    2)
        echo ""
        echo "═══════════════════════════════════════════════════════════"
        echo "                    💻 CLI TOOL DEMO                        "
        echo "═══════════════════════════════════════════════════════════"
        echo ""
        echo "The CLI tool provides a terminal-based interface with:"
        echo "  • Beautiful colored output"
        echo "  • Progress bars"
        echo "  • All the features of the web interface"
        echo ""
        echo "Usage: python cli.py <resume_file> <job_description_file>"
        echo ""
        echo "Running demo with sample data..."
        echo ""
        
        # Create temp files with sample data
        cat > /tmp/demo_resume.txt << 'EOF'
SENIOR ML ENGINEER
5+ years experience building production ML systems

EXPERIENCE:
- Built distributed inference systems processing 10M+ requests/day
- Implemented RAG pipelines using LlamaIndex and vector databases
- Led team of 3 engineers on ML infrastructure

SKILLS:
Python, PyTorch, TensorFlow, FastAPI, AWS, Docker, Kubernetes
Machine Learning, NLP, Computer Vision
EOF

        cat > /tmp/demo_job.txt << 'EOF'
Senior ML Engineer - 5+ years experience required
Strong Python and PyTorch skills
Experience with distributed systems and AWS
Master's degree preferred
EOF

        cd backend
        python cli.py /tmp/demo_resume.txt /tmp/demo_job.txt
        cd ..
        
        echo ""
        echo "Press Enter to continue..."
        read
        ;;
        
    3)
        echo ""
        echo "═══════════════════════════════════════════════════════════"
        echo "                    🔌 API DEMO                             "
        echo "═══════════════════════════════════════════════════════════"
        echo ""
        echo "The REST API allows programmatic access."
        echo ""
        echo "Endpoint: POST http://localhost:8000/match"
        echo ""
        echo "Making API request..."
        echo ""
        
        curl -X POST http://localhost:8000/match \
          -H "Content-Type: application/json" \
          -d '{
            "resume": "Senior ML Engineer with 5 years experience. Python, PyTorch, AWS.",
            "job_description": "Looking for Senior ML Engineer with Python and cloud experience."
          }' | python -m json.tool
        
        echo ""
        echo "Press Enter to continue..."
        read
        ;;
        
    4)
        echo ""
        echo "═══════════════════════════════════════════════════════════"
        echo "                    🧪 TEST SUITE                           "
        echo "═══════════════════════════════════════════════════════════"
        echo ""
        echo "Running comprehensive test suite..."
        echo ""
        cd backend
        python test_api.py
        cd ..
        echo ""
        echo "Press Enter to continue..."
        read
        ;;
        
    5)
        echo ""
        echo "═══════════════════════════════════════════════════════════"
        echo "                  📊 PROJECT STATISTICS                     "
        echo "═══════════════════════════════════════════════════════════"
        echo ""
        
        echo "📁 Files:"
        echo "   Total files: $(find . -type f | wc -l)"
        echo "   Python files: $(find . -name "*.py" | wc -l)"
        echo "   Documentation: $(find . -name "*.md" | wc -l)"
        echo ""
        
        echo "📊 Code Statistics:"
        echo "   Backend lines: $(cat backend/main.py | wc -l) (main.py)"
        echo "   Frontend lines: $(cat frontend/index.html | wc -l) (index.html)"
        echo "   Total code: ~1500+ lines"
        echo ""
        
        echo "🎯 Features:"
        echo "   ✅ Semantic similarity analysis"
        echo "   ✅ Keyword extraction"
        echo "   ✅ Skills matching"
        echo "   ✅ Experience evaluation"
        echo "   ✅ AI-powered insights"
        echo "   ✅ Beautiful web interface"
        echo "   ✅ CLI tool"
        echo "   ✅ REST API"
        echo "   ✅ Docker support"
        echo "   ✅ Comprehensive docs"
        echo ""
        
        echo "📚 Documentation:"
        ls -1 *.md
        echo ""
        
        echo "Press Enter to continue..."
        read
        ;;
        
    6)
        echo ""
        echo "═══════════════════════════════════════════════════════════"
        echo "              🚀 QUICK ANALYSIS (Sample Data)               "
        echo "═══════════════════════════════════════════════════════════"
        echo ""
        echo "Analyzing sample resume against sample job description..."
        echo ""
        
        # Use Python to make a quick API call
        python3 << 'EOF'
import requests
import json

# Load sample data
with open('data/samples.json', 'r') as f:
    samples = json.load(f)

# Make request
response = requests.post(
    'http://localhost:8000/match',
    json={
        'resume': samples['sample_resume'],
        'job_description': samples['sample_job_description']
    }
)

result = response.json()

print(f"Overall Score: {result['overall_score']:.0%}")
print(f"Semantic: {result['semantic_similarity']:.0%}")
print(f"Keywords: {result['keyword_match']:.0%}")
print(f"Skills: {result['skills_match']:.0%}")
print(f"Experience: {result['experience_match']:.0%}")
print(f"\nMatched: {', '.join(result['matched_keywords'][:5])}")
print(f"Missing: {', '.join(result['missing_keywords'][:3])}")
print(f"\nTop Recommendation: {result['recommendations'][0]}")
EOF

        echo ""
        echo "Press Enter to continue..."
        read
        ;;
        
    7)
        echo ""
        echo "═══════════════════════════════════════════════════════════"
        echo "                  📚 DOCUMENTATION                          "
        echo "═══════════════════════════════════════════════════════════"
        echo ""
        echo "Available documentation:"
        echo ""
        echo "1. GETTING_STARTED.md - Complete project overview"
        echo "2. QUICKSTART.md - 5-minute setup guide"
        echo "3. README.md - Comprehensive documentation"
        echo "4. PROJECT_OVERVIEW.md - Architecture deep-dive"
        echo "5. CONTRIBUTING.md - Contribution guidelines"
        echo ""
        read -p "Which document would you like to view? (1-5): " doc_choice
        
        case $doc_choice in
            1) less GETTING_STARTED.md ;;
            2) less QUICKSTART.md ;;
            3) less README.md ;;
            4) less PROJECT_OVERVIEW.md ;;
            5) less CONTRIBUTING.md ;;
            *) echo "Invalid choice" ;;
        esac
        ;;
        
    8)
        echo ""
        echo "═══════════════════════════════════════════════════════════"
        echo "                    🐳 DOCKER DEMO                          "
        echo "═══════════════════════════════════════════════════════════"
        echo ""
        echo "Docker setup includes:"
        echo "  • Dockerfile for backend"
        echo "  • docker-compose.yml for full stack"
        echo "  • Health checks"
        echo "  • Volume mounting"
        echo ""
        echo "To use Docker:"
        echo "  1. docker-compose up -d"
        echo "  2. Access at http://localhost:8080"
        echo "  3. Backend at http://localhost:8000"
        echo ""
        read -p "Start with Docker now? (y/n): " docker_choice
        
        if [ "$docker_choice" = "y" ]; then
            echo "Starting containers..."
            docker-compose up -d
            echo ""
            echo "Containers started!"
            echo "Web interface: http://localhost:8080"
            echo "API: http://localhost:8000"
            echo ""
            echo "To stop: docker-compose down"
        fi
        
        echo ""
        echo "Press Enter to continue..."
        read
        ;;
        
    9)
        echo ""
        echo "═══════════════════════════════════════════════════════════"
        echo "                  🎨 UI FEATURE TOUR                        "
        echo "═══════════════════════════════════════════════════════════"
        echo ""
        echo "The frontend features a distinctive editorial design:"
        echo ""
        echo "🎨 Design Elements:"
        echo "  • Playfair Display (serif headers)"
        echo "  • Work Sans (body text)"
        echo "  • Navy + Sage Green color scheme"
        echo "  • Floating gradient backgrounds"
        echo "  • Smooth fade-in animations"
        echo ""
        echo "✨ Interactive Elements:"
        echo "  • Hover effects on cards"
        echo "  • Progress bars with gradients"
        echo "  • Color-coded scores"
        echo "  • Keyword badges"
        echo "  • Animated loading states"
        echo ""
        echo "📱 Responsive:"
        echo "  • Desktop-first but mobile-friendly"
        echo "  • Adapts to screen size"
        echo "  • Touch-friendly buttons"
        echo ""
        echo "♿ Accessible:"
        echo "  • Semantic HTML"
        echo "  • Good color contrast"
        echo "  • Focus states"
        echo ""
        echo "Press Enter to continue..."
        read
        ;;
        
    0)
        echo ""
        echo "Thanks for trying Resume Matcher!"
        echo "Good luck with your job search! 🚀"
        exit 0
        ;;
        
    *)
        echo "Invalid choice!"
        ;;
esac

echo ""
echo "════════════════════════════════════════════════════════════════"
echo "                    Demo Complete! 🎉                            "
echo "════════════════════════════════════════════════════════════════"
echo ""
echo "Next Steps:"
echo "  1. Try with your actual resume"
echo "  2. Test different job descriptions"
echo "  3. Add to your GitHub portfolio"
echo "  4. Share on LinkedIn"
echo ""
echo "Documentation: See *.md files in project root"
echo "Questions? Check README.md or open an issue"
echo ""
