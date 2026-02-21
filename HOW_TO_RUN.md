# 🚀 How to Run the AI Resume Screening System

## ✅ Setup Complete!

Your system is fully installed and ready to run. Here's what to do:

---

## 🔑 Step 1: Add Your Google Gemini API Key (REQUIRED)

### Option A: Edit .env file manually
1. Open the `.env` file in a text editor
2. Find the line: `GOOGLE_API_KEY=your-google-api-key-here`
3. Replace `your-google-api-key-here` with your actual API key
4. Save the file

### Option B: Use PowerShell command
```powershell
# Replace YOUR_KEY_HERE with your actual key
$content = Get-Content .env
$content = $content -replace 'your-google-api-key-here', 'YOUR_KEY_HERE'
$content | Set-Content .env
```

### Get a Google Gemini API Key:
1. Visit: https://aistudio.google.com/app/apikey
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the key
5. Paste it in your `.env` file

**Cost**: FREE tier available! Gemini 1.5 Flash has generous free limits
- 15 requests per minute
- 1 million tokens per minute
- 1,500 requests per day
- Perfect for testing and moderate production use!

---

## 🚀 Step 2: Run the Application

### Method 1: Double-Click (Easiest)
Simply double-click the `run.bat` file in Windows Explorer

### Method 2: PowerShell Command
```powershell
.\venv\Scripts\Activate.ps1
streamlit run app.py
```

### Method 3: Command Prompt
```cmd
venv\Scripts\activate
streamlit run app.py
```

---

## 🌐 Step 3: Access the Application

After running, you'll see output like:

```
You can now view your Streamlit app in your browser.

Local URL: http://localhost:8501
Network URL: http://192.168.x.x:8501
```

The app will automatically open in your default browser!

If it doesn't open automatically, manually visit: **http://localhost:8501**

---

## 🎨 What You'll See

### Main Interface:
- **Beautiful gradient header** (purple/blue theme)
- **File upload area** for resumes (PDF, DOCX, TXT)
- **Job description text box**
- **Sidebar** with configuration options

### After Analysis:
- **Match Score Gauge** (0-100 with color zones)
- **Skills Analysis** (matched vs missing)
- **Interactive Charts** (Plotly visualizations)
- **Recruiter Summary** (3-sentence recommendation)
- **Export Buttons** (Markdown & JSON)

---

## 📝 Quick Test

### Use Sample Data:
1. Open `sample_data.py` in a text editor
2. Copy the content of `SAMPLE_RESUME_1`
3. Save it as `test_resume.txt`
4. In the app, upload `test_resume.txt`
5. Copy `SAMPLE_JOB_DESCRIPTION_1` and paste in the JD box
6. Click "🚀 Analyze Resume"
7. Wait 15-30 seconds for results

---

## ⚙️ Customization

### Adjust Scoring Weights (Sidebar):
- **Skills Match**: 40% (default)
- **Experience**: 35% (default)
- **Projects**: 25% (default)

Total must equal 100%

### Change Model Settings:
Edit `.env` file:
```env
MODEL_NAME=gemini-1.5-flash  # or gemini-1.5-pro, gemini-pro
MODEL_TEMPERATURE=0.3        # 0.0-1.0 (lower = more consistent)
```

Available Gemini Models:
- **gemini-1.5-flash**: Fast, efficient (recommended)
- **gemini-1.5-pro**: More capable, slower
- **gemini-pro**: Standard model

---

## 🛑 How to Stop

Press `Ctrl + C` in the terminal/PowerShell window

Or simply close the terminal window

---

## 🐛 Troubleshooting

### "GOOGLE_API_KEY not found"
→ Make sure you edited the `.env` file with your actual API key

### "Module not found" error
→ Run: `pip install -r requirements.txt`

### "Port 8501 already in use"
→ Run: `streamlit run app.py --server.port 8502`

### App doesn't open in browser
→ Manually visit: http://localhost:8501

### "Failed to extract text from PDF"
→ Try a different file format (DOCX or TXT)
→ Or use a text-based PDF (not scanned image)

---

## 💡 Pro Tips

1. **First Time**: Use sample data to test the system
2. **Real Use**: Provide detailed job descriptions for better matching
3. **Batch Work**: Process multiple resumes and compare results
4. **Export**: Download reports for record-keeping
5. **Customize**: Adjust weights based on role type

---

## 📊 Expected Performance

- **Startup Time**: 5-10 seconds
- **Resume Parsing**: 1-3 seconds
- **AI Analysis**: 10-20 seconds
- **Total Time**: 15-30 seconds per resume

---

## 💰 Cost Estimate

Using Google Gemini 1.5 Flash:
- **FREE TIER**: 1,500 requests/day
- **Per Resume**: FREE (within limits)
- **Paid Tier**: $0.00001875 per 1K characters input
- **Much cheaper than OpenAI!**

Perfect for both testing and production use!

---

## 🎯 Next Steps

1. ✅ Add your Google Gemini API key to `.env`
2. ✅ Run `streamlit run app.py`
3. ✅ Test with sample data
4. ✅ Try with real resumes
5. ✅ Customize for your needs

---

## 📚 Additional Resources

- **Quick Start**: `QUICK_START.md`
- **Full Documentation**: `README.md`
- **Setup Guide**: `SETUP_GUIDE.md`
- **Features List**: `FEATURES.md`
- **Project Overview**: `PROJECT_SUMMARY.md`

---

## 🎉 You're Ready!

Everything is installed and configured. Just add your API key and run the app!

**Command to run:**
```powershell
streamlit run app.py
```

**Happy screening! 🚀**
