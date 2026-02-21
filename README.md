<<<<<<< HEAD
# 🚀 AI-Powered Resume Screening & Ranking System

A production-ready, intelligent resume screening system built with **CrewAI**, **Streamlit**, and **Google Gemini**. Features a modern UI, advanced resume parsing, and accurate AI-driven candidate evaluation.

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![CrewAI](https://img.shields.io/badge/CrewAI-Latest-purple.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.31+-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

---

## ✨ Features

### 🤖 AI-Powered Analysis
- **Dual Agent System**: Specialized extraction and evaluation agents
- **Google Gemini Integration**: Fast, accurate, and cost-effective processing
- **Sequential Pipeline**: Structured data flow from parsing to ranking

### 📄 Advanced Resume Parsing
- **Multi-Format Support**: PDF, DOCX, TXT
- **Robust Extraction**: Multiple parsing strategies for best results
- **Contact Detection**: Automatic extraction of emails, phones, LinkedIn, GitHub

### 📊 Comprehensive Scoring
- **Match Score (0-100)**: Data-driven candidate evaluation
- **Customizable Weights**: Adjust skills/experience/projects importance
- **Skill Gap Analysis**: Identify critical missing qualifications
- **Detailed Reports**: Strengths, weaknesses, and recommendations

### 🎨 Modern UI/UX
- **Streamlit Interface**: Clean, responsive design
- **Interactive Visualizations**: Gauge charts, bar graphs, metrics
- **Real-time Processing**: Live feedback during analysis
- **Export Options**: Download reports in Markdown or JSON

### 🔧 Production Features
- **Environment Configuration**: Secure .env management
- **Batch Processing**: Multiple resume handling (coming soon)
- **Error Handling**: Graceful failures with helpful messages
- **Validation**: Resume quality checks and warnings

---

## 🏗️ Architecture

```
┌─────────────────┐
│  Streamlit UI   │
│  (app.py)       │
└────────┬────────┘
         │
         ▼
┌─────────────────┐      ┌──────────────────┐
│ Resume Parser   │─────▶│  CrewAI Agents   │
│ (resume_parser) │      │  (agents.py)     │
└─────────────────┘      └────────┬─────────┘
                                  │
                    ┌─────────────┴─────────────┐
                    ▼                           ▼
         ┌──────────────────┐      ┌──────────────────┐
         │ Extraction Agent │      │ Recruiter Agent  │
         │ (Parse Resume)   │─────▶│ (Analyze & Rank) │
         └──────────────────┘      └──────────────────┘
                                            │
                                            ▼
                                   ┌─────────────────┐
                                   │ Final Report    │
                                   │ (JSON/Markdown) │
                                   └─────────────────┘
```

---

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or higher
- Google Gemini API key
- pip or conda package manager

### Installation

1. **Clone or download the project**

```bash
cd resume-screening-system
```

2. **Create virtual environment** (recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

4. **Configure environment**

Create a `.env` file in the project root:

```bash
# Copy the example file
copy .env.example .env  # Windows
cp .env.example .env    # Linux/Mac
```

Edit `.env` and add your Google Gemini API key:

```env
GOOGLE_API_KEY=your-actual-api-key-here
MODEL_NAME=gemini-1.5-flash
MODEL_TEMPERATURE=0.3
```

5. **Run the application**

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

---

## 📖 Usage Guide

### Single Resume Screening

1. **Upload Resume**
   - Click "Choose a resume file"
   - Select PDF, DOCX, or TXT file
   - View extracted text in expander

2. **Provide Job Description**
   - Paste complete JD in text area
   - Include required and nice-to-have skills
   - Be specific about experience requirements

3. **Adjust Settings** (Optional)
   - Open sidebar
   - Customize scoring weights:
     - Skills Match (default: 40%)
     - Experience (default: 35%)
     - Projects (default: 25%)

4. **Analyze**
   - Click "🚀 Analyze Resume"
   - Wait for AI processing (15-30 seconds)
   - Review comprehensive results

5. **Export Results**
   - Download Markdown report
   - Download JSON data
   - Share with hiring team

### Understanding Results

#### Match Score
- **80-100**: Excellent match - Strong recommend
- **60-79**: Good match - Recommend for interview
- **40-59**: Moderate match - Consider with reservations
- **0-39**: Poor match - Not recommended

#### Skill Analysis
- **Matched Skills**: Candidate has these required skills
- **Skill Gaps**: Missing critical qualifications
- **Priority**: Gaps ranked by importance

#### Recruiter Summary
- 3-sentence executive summary
- Overall assessment
- Key strengths and concerns
- Hiring recommendation

---

## 🎯 Scoring Methodology

### Skills Match (40% default)
```
Score = (Matched Skills / Required Skills) × Weight
```
- Exact skill name matching
- Technology stack alignment
- Framework/tool proficiency

### Experience Relevance (35% default)
```
Score = Experience Quality × Weight
```
- Years of experience vs requirement
- Role seniority alignment
- Industry/domain relevance
- Achievement impact

### Project Portfolio (25% default)
```
Score = Project Quality × Weight
```
- Technology stack match
- Project complexity and scale
- Demonstrated impact
- Innovation and creativity

---

## 🔧 Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `GOOGLE_API_KEY` | Your Google Gemini API key | Required |
| `MODEL_NAME` | LLM model to use | `gemini-1.5-flash` |
| `MODEL_TEMPERATURE` | Model creativity (0-1) | `0.3` |
| `APP_TITLE` | Application title | `AI Resume Screening System` |
| `MAX_FILE_SIZE_MB` | Max upload size | `10` |

### Customizing Agents

Edit `agents.py` to modify agent behavior:

```python
# Adjust agent roles, goals, and backstories
data_extraction_agent = Agent(
    role="Your Custom Role",
    goal="Your Custom Goal",
    backstory="Your Custom Backstory",
    llm=llm
)
```

### Customizing Scoring

Modify weights in the UI sidebar or programmatically:

```python
create_tasks(
    extraction_agent,
    recruiter_agent,
    resume_text,
    job_description,
    skills_weight=50,      # Increase skills importance
    experience_weight=30,
    projects_weight=20
)
```

---

## 📁 Project Structure

```
resume-screening-system/
│
├── app.py                 # Main Streamlit application
├── agents.py              # CrewAI agent definitions
├── resume_parser.py       # Resume parsing utilities
├── requirements.txt       # Python dependencies
├── .env.example          # Environment template
├── .env                  # Your config (create this)
├── README.md             # This file
│
└── (future additions)
    ├── batch_processor.py    # Batch processing logic
    ├── database.py           # Results storage
    └── tests/                # Unit tests
```

---

## 🛠️ Advanced Features

### Adding PDF OCR Support

For image-based PDFs, add OCR capability:

```bash
pip install pytesseract pillow pdf2image
```

```python
# In resume_parser.py
from pdf2image import convert_from_path
import pytesseract

def _extract_with_ocr(self, pdf_path):
    images = convert_from_path(pdf_path)
    text = ""
    for image in images:
        text += pytesseract.image_to_string(image)
    return text
```

### Database Integration

Store results for analytics:

```python
import sqlite3

def save_result(candidate_name, score, report):
    conn = sqlite3.connect('screening_results.db')
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO results (name, score, report, timestamp)
        VALUES (?, ?, ?, datetime('now'))
    ''', (candidate_name, score, report))
    conn.commit()
    conn.close()
```

### API Endpoint

Create a REST API with FastAPI:

```python
from fastapi import FastAPI, UploadFile
app = FastAPI()

@app.post("/screen-resume")
async def screen_resume(file: UploadFile, jd: str):
    # Process and return results
    return {"score": 85, "recommendation": "RECOMMEND"}
```

---

## 💡 Tips for Best Results

### Resume Quality
- ✅ Use text-based PDFs (not scanned images)
- ✅ Include clear section headers (Experience, Skills, Projects)
- ✅ List specific technologies and tools
- ✅ Quantify achievements with metrics

### Job Description Quality
- ✅ Separate required vs nice-to-have skills
- ✅ Specify years of experience needed
- ✅ Include technology stack details
- ✅ Mention specific frameworks/tools
- ✅ Describe role responsibilities clearly

### Scoring Accuracy
- ✅ Adjust weights based on role type
- ✅ For senior roles: increase experience weight
- ✅ For technical roles: increase skills weight
- ✅ For innovative roles: increase projects weight

---

## 🐛 Troubleshooting

### Common Issues

**"GOOGLE_API_KEY not found"**
- Ensure `.env` file exists in project root
- Check API key is correctly formatted
- Restart the Streamlit app after adding key

**"Failed to extract text from PDF"**
- PDF might be image-based (needs OCR)
- Try converting to DOCX or TXT
- Check file isn't corrupted

**"Low match scores for good candidates"**
- Review job description clarity
- Ensure skills are explicitly listed
- Adjust scoring weights
- Check for skill name variations (e.g., "JS" vs "JavaScript")

**"Slow processing"**
- Normal for first run (model initialization)
- Check internet connection
- Consider using gpt-3.5-turbo for faster results

---

## 📊 Cost Estimation

Using Google Gemini 1.5 Flash:

**FREE TIER:**
- 15 requests per minute
- 1 million tokens per minute  
- 1,500 requests per day
- Perfect for testing and moderate production use!

**PAID TIER (if needed):**
| Operation | Cost |
|-----------|------|
| Input (per 1M tokens) | $0.075 |
| Output (per 1M tokens) | $0.30 |
| Single resume screening | ~$0.001-0.003 |
| Batch (10 resumes) | ~$0.01-0.03 |
| Monthly (100 resumes) | ~$0.10-0.30 |

**Much cheaper than OpenAI!**

---

## 🔮 Roadmap

- [ ] Batch processing interface
- [ ] Resume database with search
- [ ] Comparison view (multiple candidates)
- [ ] Interview question generator
- [ ] Email integration (auto-send results)
- [ ] ATS integration (Greenhouse, Lever)
- [ ] Multi-language support
- [ ] Video resume analysis
- [ ] Bias detection and mitigation

---

## 🤝 Contributing

Contributions welcome! Areas for improvement:

- Enhanced parsing algorithms
- Additional file format support
- UI/UX improvements
- Test coverage
- Documentation
- Performance optimization

---

## 📄 License

MIT License - feel free to use for commercial purposes

---

## 🙏 Acknowledgments

- **CrewAI**: Agent orchestration framework
- **Streamlit**: Beautiful UI framework
- **Google Gemini**: Fast and cost-effective LLM
- **LangChain**: LLM integration tools

---

## 📞 Support

For issues, questions, or suggestions:
- Open a GitHub issue
- Check existing documentation
- Review troubleshooting section

---

**Built with ❤️ for better hiring decisions**
=======
# AgentX
>>>>>>> c12fb07c506c34dca97e54e5373cc8c2ee47bd87
