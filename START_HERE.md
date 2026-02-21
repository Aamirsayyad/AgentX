# 👋 Welcome to AI Resume Screening System!

## 🎯 What You Got

A complete, production-ready AI resume screening system with:
- ✅ Modern Streamlit UI with beautiful visualizations
- ✅ CrewAI-powered intelligent agents
- ✅ Multi-format resume parsing (PDF, DOCX, TXT)
- ✅ Accurate AI matching and scoring
- ✅ Comprehensive documentation
- ✅ Ready to use out of the box

## 📂 Project Files (15 files)

### Core Application (4 files)
1. **app.py** - Main Streamlit UI with custom styling
2. **agents.py** - CrewAI agent definitions and tasks
3. **resume_parser.py** - Advanced resume parsing logic
4. **sample_data.py** - Test resumes and job descriptions

### Configuration (3 files)
5. **.env.example** - Environment variable template
6. **requirements.txt** - Python dependencies
7. **.gitignore** - Git exclusions

### Quick Start (3 files)
8. **run.bat** - Windows launcher
9. **run.sh** - Mac/Linux launcher
10. **verify_setup.py** - Installation checker

### Documentation (5 files)
11. **README.md** - Complete documentation (comprehensive)
12. **SETUP_GUIDE.md** - Installation instructions (detailed)
13. **QUICK_START.md** - 5-minute quick start (fast)
14. **FEATURES.md** - Feature checklist (what's included)
15. **PROJECT_SUMMARY.md** - Project overview (executive summary)

## 🚀 Get Started in 3 Steps

### 1️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 2️⃣ Add Your OpenAI API Key
```bash
# Copy template
copy .env.example .env

# Edit .env and add:
OPENAI_API_KEY=sk-your-key-here
```

### 3️⃣ Run the App
```bash
streamlit run app.py
```

**That's it!** The app opens at http://localhost:8501

## 📖 Which Document to Read?

Choose based on your needs:

| If you want to... | Read this |
|-------------------|-----------|
| **Start immediately** | QUICK_START.md |
| **Understand everything** | README.md |
| **Install step-by-step** | SETUP_GUIDE.md |
| **See what's included** | FEATURES.md |
| **Get executive overview** | PROJECT_SUMMARY.md |
| **Troubleshoot issues** | SETUP_GUIDE.md (Troubleshooting section) |

## 🎨 Key Features

### 🤖 AI-Powered
- Dual agent system (Extraction + Recruiter)
- GPT-4o-mini for cost-efficiency
- Sequential pipeline processing
- Intelligent skill matching

### 📄 Smart Parsing
- PDF support (multiple methods)
- DOCX support
- TXT support
- Automatic text cleaning
- Contact info extraction

### 📊 Comprehensive Scoring
- Match score (0-100)
- Customizable weights
- Skill gap analysis
- Detailed recommendations
- 3-sentence summary

### 🎨 Beautiful UI
- Modern gradient design
- Interactive charts
- Real-time feedback
- Export to Markdown/JSON
- Responsive layout

## 💡 Quick Test

Want to test immediately? Use the included sample data:

1. Run the app: `streamlit run app.py`
2. Open `sample_data.py` in a text editor
3. Copy `SAMPLE_RESUME_1` content to a text file
4. Upload that file in the app
5. Copy `SAMPLE_JOB_DESCRIPTION_1` and paste in the app
6. Click "Analyze Resume"
7. See results in 15-30 seconds!

## 🔧 System Requirements

- **Python**: 3.10 or higher
- **OS**: Windows, Mac, or Linux
- **RAM**: 2GB minimum
- **Internet**: Required for OpenAI API
- **OpenAI API Key**: Required (get from platform.openai.com)

## 💰 Cost Estimate

Using GPT-4o-mini:
- **Per resume**: $0.01 - $0.03
- **100 resumes**: $1 - $3
- **Very affordable** for high-volume screening

## 🎯 What Makes This Special?

1. **Production-Ready**: Not a demo, ready for real use
2. **Beautiful UI**: Modern design with Streamlit
3. **Accurate AI**: CrewAI agents with GPT-4o-mini
4. **Well-Documented**: 5 comprehensive guides
5. **Easy Setup**: Works in minutes
6. **Flexible**: Customizable scoring weights
7. **Complete**: Parsing, analysis, export, everything included

## 🆘 Need Help?

1. **Quick issues**: Check QUICK_START.md
2. **Installation problems**: See SETUP_GUIDE.md (Troubleshooting)
3. **Understanding features**: Read FEATURES.md
4. **General questions**: Check README.md
5. **Verify setup**: Run `python verify_setup.py`

## 📈 Next Steps

After getting it running:

1. **Test with sample data** (included)
2. **Try your own resumes** (upload real files)
3. **Customize scoring weights** (in sidebar)
4. **Export reports** (Markdown or JSON)
5. **Integrate with your workflow** (API, database, etc.)

## 🎓 Learning Path

**Beginner**: QUICK_START.md → Try sample data → Read README.md
**Intermediate**: SETUP_GUIDE.md → Customize agents.py → Explore features
**Advanced**: Read all docs → Modify code → Add integrations

## ✨ Pro Tips

- 📝 Use detailed job descriptions for better matching
- 🎯 Adjust weights based on role type (technical vs managerial)
- 💾 Export reports for record-keeping
- 🔄 Test with multiple resumes to calibrate scoring
- 📊 Review skill gaps to improve job descriptions

## 🎉 You're All Set!

Everything you need is here. The system is:
- ✅ Complete and functional
- ✅ Well-documented
- ✅ Easy to use
- ✅ Production-ready
- ✅ Customizable

**Ready to start? Run:**
```bash
streamlit run app.py
```

---

**Questions? Check the documentation files above!**
**Issues? Run `python verify_setup.py` to diagnose.**

**Happy screening! 🚀**
