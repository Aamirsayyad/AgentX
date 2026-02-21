# 🚀 Complete Setup Guide

Step-by-step instructions to get your AI Resume Screening System running.

---

## 📋 Prerequisites Checklist

Before starting, ensure you have:

- [ ] Python 3.10 or higher installed
- [ ] pip package manager
- [ ] OpenAI API account and key
- [ ] Text editor (VS Code, PyCharm, etc.)
- [ ] Terminal/Command Prompt access
- [ ] Internet connection

---

## 🔧 Step-by-Step Installation

### Step 1: Verify Python Installation

Open terminal/command prompt and check Python version:

```bash
python --version
# or
python3 --version
```

Expected output: `Python 3.10.x` or higher

If Python is not installed:
- **Windows**: Download from [python.org](https://www.python.org/downloads/)
- **Mac**: `brew install python@3.10`
- **Linux**: `sudo apt install python3.10`

### Step 2: Create Project Directory

```bash
# Create and navigate to project folder
mkdir resume-screening-system
cd resume-screening-system
```

### Step 3: Set Up Virtual Environment

**Why?** Isolates project dependencies from system Python.

**Windows:**
```cmd
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` in your terminal prompt.

### Step 4: Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

This will install:
- CrewAI (agent framework)
- Streamlit (UI framework)
- LangChain (LLM integration)
- OpenAI (API client)
- Resume parsing libraries
- Visualization tools

**Installation time:** 2-5 minutes depending on internet speed.

### Step 5: Get OpenAI API Key

1. Go to [platform.openai.com](https://platform.openai.com/)
2. Sign up or log in
3. Navigate to API Keys section
4. Click "Create new secret key"
5. Copy the key (starts with `sk-`)
6. **Important**: Save it securely - you won't see it again!

**Cost**: GPT-4o-mini is very affordable (~$0.01-0.03 per resume)

### Step 6: Configure Environment

Create `.env` file in project root:

```bash
# Windows
copy .env.example .env

# Mac/Linux
cp .env.example .env
```

Edit `.env` file with your favorite text editor:

```env
# Required: Your OpenAI API key
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxx

# Optional: Model configuration
MODEL_NAME=gpt-4o-mini
MODEL_TEMPERATURE=0.3

# Optional: App settings
APP_TITLE=AI Resume Screening System
APP_ICON=📋
MAX_FILE_SIZE_MB=10
```

**Security Note**: Never commit `.env` to version control!

### Step 7: Verify Installation

Test that everything is installed correctly:

```bash
python -c "import streamlit; import crewai; import langchain; print('✅ All dependencies installed!')"
```

Expected output: `✅ All dependencies installed!`

### Step 8: Launch Application

```bash
streamlit run app.py
```

Expected output:
```
  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.x.x:8501
```

The app will automatically open in your default browser!

---

## 🎯 First Run Checklist

Once the app is running:

- [ ] You see the main header "AI Resume Screening System"
- [ ] Sidebar shows model configuration
- [ ] File uploader is visible
- [ ] No error messages in terminal
- [ ] No red error boxes in browser

---

## 🧪 Test the System

### Quick Test with Sample Data

1. **Prepare a test resume** (or use the sample in the code)
   - Create a simple TXT file with resume content
   - Or download a sample PDF resume

2. **Prepare a job description**
   - Copy a real JD from your company
   - Or use the sample JD in the code

3. **Run analysis**
   - Upload the resume file
   - Paste the job description
   - Click "🚀 Analyze Resume"
   - Wait 15-30 seconds for results

4. **Verify output**
   - Match score appears (0-100)
   - Skills analysis shows matched/missing skills
   - Recruiter summary is generated
   - Export buttons work

---

## 🐛 Troubleshooting Installation

### Issue: "Python not found"

**Solution:**
- Ensure Python is in system PATH
- Try `python3` instead of `python`
- Reinstall Python with "Add to PATH" checked

### Issue: "pip not found"

**Solution:**
```bash
python -m ensurepip --upgrade
```

### Issue: "Permission denied" during pip install

**Solution:**
```bash
# Use --user flag
pip install --user -r requirements.txt

# Or use sudo (Linux/Mac)
sudo pip install -r requirements.txt
```

### Issue: "Failed to build wheel for X"

**Solution:**
```bash
# Install build tools
# Windows: Install Visual C++ Build Tools
# Mac: xcode-select --install
# Linux: sudo apt install build-essential
```

### Issue: "Module not found" when running app

**Solution:**
```bash
# Ensure virtual environment is activated
# Check with:
which python  # Mac/Linux
where python  # Windows

# Should point to venv directory
```

### Issue: "OPENAI_API_KEY not found"

**Solution:**
- Verify `.env` file exists in project root
- Check file is named exactly `.env` (not `.env.txt`)
- Ensure no spaces around `=` in `.env`
- Restart Streamlit after editing `.env`

### Issue: "Rate limit exceeded" from OpenAI

**Solution:**
- Check your OpenAI account has credits
- Add payment method at platform.openai.com
- Wait a few minutes and retry

### Issue: "Port 8501 already in use"

**Solution:**
```bash
# Use different port
streamlit run app.py --server.port 8502

# Or kill existing process
# Windows: taskkill /F /IM streamlit.exe
# Mac/Linux: pkill -f streamlit
```

---

## 🔄 Updating the System

To update dependencies:

```bash
# Activate virtual environment first
pip install --upgrade -r requirements.txt
```

To update Streamlit:

```bash
pip install --upgrade streamlit
```

---

## 🗑️ Uninstallation

To completely remove the system:

```bash
# Deactivate virtual environment
deactivate

# Remove project directory
cd ..
rm -rf resume-screening-system  # Mac/Linux
rmdir /s resume-screening-system  # Windows
```

---

## 🚀 Next Steps

After successful installation:

1. **Customize agents** - Edit `agents.py` for your use case
2. **Adjust scoring** - Modify weights in sidebar
3. **Test with real data** - Use actual resumes and JDs
4. **Integrate with ATS** - Connect to your hiring system
5. **Deploy to cloud** - Host on Streamlit Cloud or AWS

---

## 📚 Additional Resources

- [Streamlit Documentation](https://docs.streamlit.io/)
- [CrewAI Documentation](https://docs.crewai.com/)
- [OpenAI API Reference](https://platform.openai.com/docs/)
- [Python Virtual Environments](https://docs.python.org/3/tutorial/venv.html)

---

## 💬 Getting Help

If you're stuck:

1. Check this guide's troubleshooting section
2. Review error messages carefully
3. Search for error on Google/Stack Overflow
4. Check project README.md
5. Open a GitHub issue with:
   - Your OS and Python version
   - Full error message
   - Steps to reproduce

---

**Setup should take 10-15 minutes total. Happy screening! 🎉**
