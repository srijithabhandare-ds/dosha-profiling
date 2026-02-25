# 🔧 INSTALLATION, SETUP & TROUBLESHOOTING GUIDE

## 📋 TABLE OF CONTENTS
1. [System Requirements](#system-requirements)
2. [Installation Methods](#installation-methods)
3. [Troubleshooting](#troubleshooting)
4. [First Run Checklist](#first-run-checklist)
5. [Common Issues & Solutions](#common-issues--solutions)
6. [Performance Optimization](#performance-optimization)
7. [Deployment Options](#deployment-options)

---

## 🖥️ SYSTEM REQUIREMENTS

### Minimum Requirements
- **OS**: Windows 7+, macOS 10.12+, Linux (Ubuntu 18.04+)
- **Python**: 3.8 or higher (3.13.7 recommended)
- **RAM**: 2GB minimum (4GB recommended)
- **Disk Space**: 500MB for installation
- **Internet**: Required for initial pip install

### Recommended Configuration
- **OS**: Windows 10/11, macOS Big Sur+, Ubuntu 20.04+
- **Python**: 3.11 - 3.13 (latest stable)
- **RAM**: 8GB+
- **Disk Space**: 1GB for dependencies
- **Browser**: Chrome, Firefox, Safari, Edge (modern versions)
- **Network**: Stable internet connection

### Python Version Check
```bash
python --version
# Should output: Python 3.8.x or higher
```

---

## 💾 INSTALLATION METHODS

### METHOD 1: AUTOMATIC (Recommended)

#### Windows (PowerShell)
```powershell
# 1. Navigate to project
cd "c:\Users\User\Desktop\Dosha profiling"

# 2. Create virtual environment
python -m venv .venv

# 3. Activate environment
.venv\Scripts\activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Run application
streamlit run app.py
```

#### macOS/Linux (Terminal)
```bash
# 1. Navigate to project
cd ~/Desktop/Dosha\ profiling

# 2. Create virtual environment
python3 -m venv .venv

# 3. Activate environment
source .venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Run application
streamlit run app.py
```

### METHOD 2: MANUAL INSTALLATION

#### Step 1: Create Virtual Environment
```bash
# Windows
python -m venv .venv

# macOS/Linux
python3 -m venv .venv
```

#### Step 2: Activate Virtual Environment
```bash
# Windows (PowerShell)
.venv\Scripts\Activate.ps1

# Windows (Command Prompt)
.venv\Scripts\activate.bat

# macOS/Linux
source .venv/bin/activate
```

#### Step 3: Install Dependencies One by One
```bash
pip install streamlit==1.28.1
pip install pandas==2.0.3
pip install plotly==5.17.0
```

#### Step 4: Verify Installation
```bash
pip list
# Should show: streamlit, pandas, plotly
```

#### Step 5: Run Application
```bash
streamlit run app.py
```

### METHOD 3: USING ANACONDA (Alternative)

```bash
# Create conda environment
conda create -n dosha python=3.11

# Activate environment
conda activate dosha

# Install packages
conda install -c conda-forge streamlit pandas plotly

# Run app
streamlit run app.py
```

---

## 🚀 FIRST RUN CHECKLIST

- [ ] Python installed and accessible
- [ ] Navigated to project directory
- [ ] Virtual environment created
- [ ] Virtual environment activated
- [ ] Dependencies installed successfully
- [ ] No error messages in terminal
- [ ] Browser opens automatically
- [ ] Application displays in browser
- [ ] All questions load properly
- [ ] Can answer all questions
- [ ] Calculate button works
- [ ] Results display correctly
- [ ] Charts render
- [ ] Can retake quiz
- [ ] No console errors

---

## 🐛 TROUBLESHOOTING

### ISSUE 1: Python Not Found

**Error:**
```
'python' is not recognized as an internal or external command
```

**Solution:**
```bash
# Option A: Use python3
python3 --version
python3 -m venv .venv

# Option B: Add Python to PATH (Windows)
# 1. Go to System Environment Variables
# 2. Add Python installation folder to PATH
# 3. Restart terminal

# Option C: Check installation
# Windows: Control Panel → Programs → Python
# macOS/Linux: which python3
```

### ISSUE 2: Virtual Environment Not Activating

**Error:**
```
.venv\Scripts\activate : File cannot be loaded because running scripts is disabled
```

**Solution (Windows PowerShell):**
```powershell
# Enable script execution (one-time)
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Then activate
.venv\Scripts\Activate.ps1
```

**Alternative (Command Prompt):**
```cmd
.venv\Scripts\activate.bat
```

### ISSUE 3: Streamlit Not Found

**Error:**
```
streamlit : The term 'streamlit' is not recognized
```

**Solutions:**
```bash
# Option A: Reinstall streamlit
pip install --upgrade streamlit

# Option B: Use python module directly
python -m streamlit run app.py

# Option C: Check virtual environment activated
which streamlit  # macOS/Linux
where streamlit  # Windows
```

### ISSUE 4: Module Import Errors

**Error:**
```
ModuleNotFoundError: No module named 'streamlit'
```

**Solutions:**
```bash
# Option A: Verify virtual environment activated
# (Should show path with .venv)

# Option B: Reinstall all dependencies
pip install --upgrade pip
pip install -r requirements.txt

# Option C: Check pip is using correct Python
pip --version
# Should show Python version that matches your env
```

### ISSUE 5: Port Already in Use

**Error:**
```
[ERROR] Unable to acquire port 8501
```

**Solutions:**
```bash
# Option A: Use different port
streamlit run app.py --server.port 8502

# Option B: Kill process using port 8501
# Windows (PowerShell)
Get-Process | Where-Object {$_.Port -eq 8501} | Stop-Process

# macOS/Linux
lsof -i :8501 | awk 'NR!=1 {print $2}' | xargs kill -9
```

### ISSUE 6: Charts Not Displaying

**Error:**
```
Chart/visualization not showing in browser
```

**Solutions:**
```bash
# Option A: Clear browser cache
# Ctrl+Shift+Delete (most browsers)

# Option B: Reinstall plotly
pip install --upgrade plotly

# Option C: Try different browser
# Use Chrome, Firefox, or Edge

# Option D: Check Streamlit cache
streamlit cache clear
```

### ISSUE 7: Slow Performance

**Error:**
```
Application running slowly / unresponsive
```

**Solutions:**
```bash
# Option A: Restart application
# Ctrl+C in terminal, then streamlit run app.py

# Option B: Close browser tabs
# Reduces memory usage

# Option C: Check system resources
# Monitor CPU/RAM usage

# Option D: Update packages
pip install --upgrade streamlit pandas plotly

# Option E: Clear cache
streamlit cache clear
```

### ISSUE 8: Questions Not Loading

**Error:**
```
Questions section blank or not displaying
```

**Solutions:**
```bash
# Option A: Verify app.py is not corrupted
python -m py_compile app.py

# Option B: Check syntax
# Look for errors in terminal output

# Option C: Restart application
# Ctrl+C and streamlit run app.py

# Option D: Clear session cache
# Ctrl+R (refresh) in browser

# Option E: Try private/incognito window
```

---

## 📊 PERFORMANCE OPTIMIZATION

### 1. Improve Load Time

```bash
# Use streamlit caching
@st.cache_data
def load_questions():
    return get_questions()

# Clear unnecessary cache
streamlit cache clear

# Close background processes
# Free up RAM and CPU
```

### 2. Optimize Memory Usage

```python
# Use efficient data structures
questions = dict()  # Instead of large lists

# Delete unused variables
del large_variable

# Use generators for large datasets
def question_generator():
    for q in questions:
        yield q
```

### 3. Browser Optimization

- Clear browser cache regularly
- Use latest browser version
- Close unnecessary tabs
- Disable browser extensions
- Use hardware acceleration

### 4. System Optimization

```bash
# Monitor resources
# Windows Task Manager: Ctrl+Shift+Esc
# macOS: Activity Monitor
# Linux: htop

# Close background programs
# Increase available RAM
# Check disk space (need 1GB+ free)
```

---

## 🌍 DEPLOYMENT OPTIONS

### OPTION 1: LOCAL DEPLOYMENT (Current Setup)

**Pros:**
- ✅ No setup cost
- ✅ Complete control
- ✅ Immediate access
- ✅ Full customization

**Cons:**
- ❌ Only accessible locally
- ❌ Requires manual running
- ❌ Requires Python installation

**Steps:**
```bash
cd "Dosha profiling"
streamlit run app.py
```

### OPTION 2: STREAMLIT CLOUD (FREE)

**Pros:**
- ✅ Free hosting
- ✅ Auto-deploy from GitHub
- ✅ Accessible globally
- ✅ Easy setup

**Cons:**
- ❌ Limited compute
- ❌ Cold starts
- ❌ Public by default

**Setup Steps:**
1. Push code to GitHub
2. Visit Streamlit Cloud
3. Connect GitHub account
4. Deploy app
5. Share public URL

### OPTION 3: DOCKER DEPLOYMENT

**Pros:**
- ✅ Portable
- ✅ Reproducible
- ✅ Scalable
- ✅ Easy to maintain

**Cons:**
- ❌ Requires Docker knowledge
- ❌ Slightly more complex

**Dockerfile:**
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501"]
```

**Run:**
```bash
docker build -t dosha-app .
docker run -p 8501:8501 dosha-app
```

### OPTION 4: HEROKU DEPLOYMENT

**Setup:**
```bash
# Install Heroku CLI
# Login
heroku login

# Create app
heroku create dosha-profiling

# Deploy
git push heroku main

# Open app
heroku open
```

### OPTION 5: ENTERPRISE DEPLOYMENT

**Requirements:**
- Linux server (Ubuntu 20.04+)
- Nginx/Apache web server
- SSL certificate
- Database (optional)
- Authentication (optional)

**Setup:**
```bash
# SSH into server
ssh user@server.com

# Clone repository
git clone <repo-url>

# Setup environment
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Configure Nginx
# Point to localhost:8501

# Setup systemd service
sudo nano /etc/systemd/system/dosha.service
```

---

## ✅ VERIFICATION STEPS

### After Installation, Verify:

1. **Python Installation**
   ```bash
   python --version  # Should be 3.8+
   ```

2. **Virtual Environment**
   ```bash
   # Should show (.venv) or similar prefix
   which python  # or where python (Windows)
   ```

3. **Package Installation**
   ```bash
   pip list  # Should show streamlit, pandas, plotly
   ```

4. **Application Startup**
   ```bash
   streamlit run app.py
   # Should show "You can now view your Streamlit app"
   ```

5. **Browser Access**
   - Open http://localhost:8501
   - Should load without errors

6. **Functionality Test**
   - Answer all questions
   - Click Calculate button
   - See results display
   - View charts and recommendations

---

## 📞 GETTING HELP

### Before Asking for Help, Try:

1. Read error messages carefully
2. Check terminal output
3. Review troubleshooting section
4. Search online for error message
5. Check if all dependencies installed
6. Try restarting application
7. Clear browser cache
8. Try different browser

### Resources:

- **Streamlit Docs**: https://docs.streamlit.io
- **Python Docs**: https://docs.python.org
- **Plotly Docs**: https://plotly.com/python/
- **Pandas Docs**: https://pandas.pydata.org/docs/
- **Stack Overflow**: Search your error

### Support Channels:

- Review inline code comments
- Check README.md for details
- Review QUICKSTART.md for setup
- Check VISUAL_GUIDE.md for architecture
- Review PROJECT_SUMMARY.md for overview

---

## 🎯 QUICK FIX COMMANDS

```bash
# Clear cache
streamlit cache clear

# Reinstall everything
pip install --upgrade pip
pip install --force-reinstall -r requirements.txt

# Check versions
python --version
pip --version
streamlit --version

# Test imports
python -c "import streamlit; import pandas; import plotly; print('All imports successful')"

# Run with verbose output
streamlit run app.py --logger.level=debug

# Run on different port
streamlit run app.py --server.port 8502

# Full reset (WARNING: Deletes virtual env)
rm -r .venv
python -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\activate (Windows)
pip install -r requirements.txt
streamlit run app.py
```

---

## 📈 MAINTENANCE CHECKLIST

Regular maintenance (weekly):
- [ ] Check for package updates: `pip list --outdated`
- [ ] Review error logs
- [ ] Test all features
- [ ] Monitor performance

Monthly maintenance:
- [ ] Update dependencies: `pip install --upgrade -r requirements.txt`
- [ ] Backup user data (if implemented)
- [ ] Review documentation
- [ ] Check for security updates

Quarterly maintenance:
- [ ] Full system audit
- [ ] Performance optimization
- [ ] Code review
- [ ] Plan enhancements

---

## 🚀 NEXT STEPS

After successful installation:

1. **Explore the Application**
   - Answer questionnaire
   - View your dosha profile
   - Read recommendations

2. **Customize (Optional)**
   - Modify colors
   - Add new questions
   - Update recommendations

3. **Deploy (Optional)**
   - Choose deployment option
   - Configure deployment
   - Share with others

4. **Extend (Future)**
   - Add database
   - Implement user accounts
   - Add advanced features

---

## ✨ YOU'RE ALL SET!

The application is ready to use. If you encounter any issues:

1. Check troubleshooting section
2. Review error messages
3. Try quick fix commands
4. Restart application
5. Clear cache and try again

**Happy profiling! 🌿**

---

**Last Updated**: January 30, 2026  
**Status**: ✅ Complete  
**Version**: 1.0
