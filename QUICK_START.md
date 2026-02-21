# ⚡ Quick Start Guide

Get up and running in 5 minutes!

## 🚀 Installation (3 steps)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Configure API Key
```bash
# Copy example file
copy .env.example .env    # Windows
cp .env.example .env      # Mac/Linux

# Edit .env and add your OpenAI API key
OPENAI_API_KEY=sk-your-actual-key-here
```

### Step 3: Run Application
```bash
streamlit run app.py
```

Or use quick start scripts:
- Windows: Double-click `run.bat`
- Mac/Linux: `chmod +x run.sh && ./run.sh`

## ✅ Verify Installation

Run the verification script:
```bash
python verify_setup.py
```

## 🎯 First Use

1. **Upload Resume** - Click "Choose a resume file" (PDF, DOCX, or TXT)
2. **Paste Job Description** - Copy/paste the full JD
3. **Click Analyze** - Wait 15-30 seconds
4. **Review Results** - See match score, gaps, and recommendations
5. **Export Report** - Download as Markdown or JSON

## 📝 Test with Sample Data

The system includes sample resumes and job descriptions in `sample_data.py`:

```python
from sample_data import get_sample

# Get sample data
data = get_sample("senior_engineer")
print(data["resume"])
print(data["job_description"])
```

## 🎨 Customize Scoring

In the sidebar, adjust weights:
- **Skills Match**: 40% (default)
- **Experience**: 35% (default)
- **Projects**: 25% (default)

Total must equal 100%.

## 🆘 Troubleshooting

**"OPENAI_API_KEY not found"**
→ Create `.env` file with your API key

**"Failed to extract text"**
→ Try different file format (PDF → DOCX → TXT)

**"Module not found"**
→ Run `pip install -r requirements.txt`

**"Port already in use"**
→ Run `streamlit run app.py --server.port 8502`

## 📚 Learn More

- Full documentation: `README.md`
- Detailed setup: `SETUP_GUIDE.md`
- Feature list: `FEATURES.md`
- Project overview: `PROJECT_SUMMARY.md`

## 💡 Pro Tips

1. **Better Results**: Provide detailed job descriptions with specific skills
2. **Faster Processing**: Use shorter resumes and JDs for testing
3. **Accurate Scoring**: Adjust weights based on role type
4. **Export Reports**: Save results for comparison and record-keeping

---

**Ready to screen resumes? Run `streamlit run app.py` now! 🚀**
