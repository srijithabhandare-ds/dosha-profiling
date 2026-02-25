# 🚀 QUICK START GUIDE - Dosha Profiling System

## ⚡ 5-Minute Setup

### Step 1: Navigate to Project Directory
```bash
cd "c:\Users\User\Desktop\Dosha profiling"
```

### Step 2: Activate Virtual Environment (if needed)
```bash
# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate
```

### Step 3: Install Dependencies (if not already installed)
```bash
pip install -r requirements.txt
```

### Step 4: Run the Application
```bash
streamlit run app.py
```

### Step 5: Open in Browser
The app automatically opens at: `http://localhost:8501`

---

## 📋 Using the Application

### Step 1: Answer All Questions
- Navigate through 4 questionnaire sections
- Answer 20 carefully-crafted MCQ questions
- All questions must be answered to proceed
- Progress is saved automatically

### Step 2: Get Your Results
- Click **"Calculate My Dosha Profile"** button
- Instant analysis of your constitution
- Beautiful dashboard with visualizations

### Step 3: View Recommendations
- **6 Recommendation Categories**:
  - 🥗 Diet suggestions
  - 🧘 Yoga poses
  - 📅 Daily routine tips
  - 😴 Sleep advice
  - 🚫 Habits to avoid
  - 💊 Supplements

### Step 4: Explore Additional Features
- 📊 Charts and visualizations
- 🌍 Seasonal adjustments
- ⚖️ Balance maintenance tips
- 🚨 Early warning signs
- 📄 Detailed report summary

### Step 5: Retake or Share
- 🔄 Retake the quiz anytime
- 💾 Save your results
- 📤 Share with friends
- 🎓 Learn more about Ayurveda

---

## 🎨 Interface Overview

```
┌─────────────────────────────────────┐
│  🌿 DOSHA PROFILING SYSTEM 🌿      │
│  Personalized Holistic Health       │
└─────────────────────────────────────┘

STEP 1: QUESTIONNAIRE SECTION
┌─────────────────────────────────────┐
│ 📋 Please Answer the Following      │
│                                     │
│ 🧬 Ayurveda Parameters              │
│ └─ Question 1: Body Frame           │
│ └─ Question 2: Skin Type            │
│ └─ ... (7 questions)                │
│                                     │
│ 🧘 Yoga & Mind-Body Parameters      │
│ └─ ... (4 questions)                │
│                                     │
│ 🌿 Naturopathy & Lifestyle          │
│ └─ ... (4 questions)                │
│                                     │
│ ⚕️ Unani, Homeopathy & Siddha       │
│ └─ ... (2 questions)                │
│                                     │
│ [✨ Calculate My Dosha Profile]     │
└─────────────────────────────────────┘

STEP 2: RESULTS DASHBOARD
┌─────────────────────────────────────┐
│ 🎯 YOUR DOSHA PROFILE RESULTS       │
│                                     │
│ ┌──────────────┐  ┌──────────────┐ │
│ │ 🟣 PRIMARY   │  │ 🔴 SECONDARY │ │
│ │   VATA       │  │    PITTA     │ │
│ │   65.2%      │  │    25.8%     │ │
│ └──────────────┘  └──────────────┘ │
│                                     │
│ 📊 CHARTS & VISUALIZATIONS          │
│ [Pie Chart]      [Bar Chart]        │
│                                     │
│ 🧬 DOSHA DESCRIPTIONS               │
│ [Vata Card] [Pitta Card] [Kapha]   │
│                                     │
│ 🌿 PERSONALIZED RECOMMENDATIONS    │
│ [Tabs: Diet|Yoga|Routine|Sleep...]  │
│                                     │
│ 🌍 SEASONAL ADJUSTMENTS             │
│ 🚨 EARLY WARNING SIGNS              │
│ ⚖️ BALANCE MAINTENANCE               │
│                                     │
│ [Buttons] 🔄 Retake | 💾 Save | ...│
└─────────────────────────────────────┘
```

---

## 🎯 Understanding Your Results

### Example Result: Primary Dosha = Vata

**What it means:**
- Your constitution is dominated by Air + Space elements
- You tend to be creative, quick-moving, and adaptable
- You benefit from grounding, warm, nourishing practices

**Immediate Actions:**
1. Focus on warm, cooked foods
2. Practice grounding meditation
3. Maintain consistent daily routine
4. Get regular oil massage (Abhyanga)
5. Ensure 8 hours quality sleep

---

## 💾 Saving & Sharing Results

### Save Results
```
Click "💾 Save Results" button
→ Copies to clipboard and creates local file
```

### Share with Friends
```
Click "📤 Share Results" button
→ Get shareable summary
→ Compare dosha types with friends
```

### Download Report (Future Feature)
```
Coming in Phase 2:
→ PDF health report
→ Personalized recommendations document
→ Email delivery option
```

---

## 🧠 How Dosha Scoring Works

### Algorithm Explanation

```
For each question answered:

┌─────────────────────────────────────┐
│ Example: "What is your body frame?" │
│                                     │
│ Option A: "Thin & lean"             │
│ → Vata: +3, Pitta: 0, Kapha: 0     │
│                                     │
│ Option B: "Medium & athletic"       │
│ → Vata: 0, Pitta: +3, Kapha: 0     │
│                                     │
│ Option C: "Heavyset & sturdy"       │
│ → Vata: 0, Pitta: 0, Kapha: +3     │
└─────────────────────────────────────┘

After all 20 questions:
Total Vata Score:   45 points
Total Pitta Score:  30 points
Total Kapha Score:  25 points
TOTAL:              100 points

Percentages:
Vata:  45/100 = 45%  (Primary)
Pitta: 30/100 = 30%  (Secondary)
Kapha: 25/100 = 25%  (Tertiary)

Result: Vata-Pitta Constitution ✅
```

---

## ⚠️ Important Notes

### Medical Disclaimer
- ❌ NOT a medical diagnosis tool
- ⚠️ Consult healthcare professionals
- ✅ Educational information only
- 🔄 Use alongside professional medical care

### Best Practices
- Answer questions honestly
- Don't rush through questions
- Retake periodically (every 3-6 months)
- Implement recommendations gradually
- Monitor how changes make you feel

---

## 🔧 Troubleshooting

### Issue: Application won't start
```
Solution:
1. Check Python is installed: python --version
2. Check virtual environment: .venv\Scripts\activate
3. Reinstall packages: pip install -r requirements.txt
4. Restart Streamlit: streamlit run app.py
```

### Issue: Visualizations not showing
```
Solution:
1. Check Plotly is installed: pip install plotly
2. Clear browser cache
3. Refresh page (F5)
4. Restart application
```

### Issue: Questions not loading
```
Solution:
1. Check app.py file is not corrupted
2. Verify Python syntax: python -m py_compile app.py
3. Clear session cache in Streamlit
4. Try incognito browser window
```

---

## 📱 Features Checklist

### ✅ Implemented Features
- [x] 20 MCQ questions across 4 categories
- [x] Rule-based scoring algorithm
- [x] Beautiful gradient UI
- [x] Color-coded doshas (Vata/Pitta/Kapha)
- [x] Interactive charts (pie & bar)
- [x] 6 recommendation categories
- [x] Seasonal adjustments
- [x] Early warning signs
- [x] Balance maintenance tips
- [x] Retake/Reset button
- [x] Detailed report section
- [x] Professional styling
- [x] Responsive design
- [x] Complete documentation

### 🚀 Coming Soon (Future Phases)
- [ ] PDF report generation
- [ ] User history tracking
- [ ] AI personalization
- [ ] Mobile app
- [ ] Video yoga sessions
- [ ] Recipe recommendations
- [ ] Chatbot support
- [ ] Practitioner network

---

## 📞 Getting Help

### Documentation
- Read `README.md` for full documentation
- Check comments in `app.py` for code explanation
- Review inline docstrings for function details

### Troubleshooting Steps
1. Check if all dependencies are installed
2. Verify Python version (3.8+)
3. Review error messages in terminal
4. Clear browser cache
5. Restart application

### Contact & Support
- Review code comments for implementation details
- Check Streamlit documentation: https://docs.streamlit.io
- Explore Ayurvedic resources for health guidance

---

## 🎓 Learning Resources

### About Ayurveda & Doshas
- **3 Doshas**: Vata (Air), Pitta (Fire), Kapha (Water)
- **Constitution**: Combination of your primary & secondary dosha
- **Imbalance**: When one dosha becomes excessive
- **Balance**: Key to optimal health and wellness

### Yoga & Wellness
- Practice dosha-specific yoga poses
- Use breathing techniques (pranayama) for balance
- Incorporate meditation and mindfulness
- Combine with proper diet and lifestyle

### Integration with Naturopathy
- Natural, whole-food diet
- Seasonal eating patterns
- Outdoor activity and nature connection
- Herbal and natural supplements

---

## 💡 Tips for Best Results

### Before Taking the Quiz
✅ Find a quiet, comfortable place  
✅ Think honestly about your patterns  
✅ Don't overthink - go with intuition  
✅ Set aside 10-15 minutes  

### After Getting Results
✅ Read recommendations carefully  
✅ Implement one change at a time  
✅ Track how you feel over time  
✅ Retake after 3-6 months  
✅ Share with friends and family  

### For Healthcare Practitioners
✅ Use as patient education tool  
✅ Reference for lifestyle counseling  
✅ Starting point for deeper consultation  
✅ Trackable baseline for progress  

---

## 🎉 You're Ready to Go!

**Your Dosha Profiling journey starts now!**

1. Run the app
2. Answer questions honestly
3. Discover your unique constitution
4. Implement personalized recommendations
5. Track your wellness journey
6. Share with others

**Remember**: This is the beginning of a holistic wellness journey. Use the insights wisely and always consult qualified healthcare professionals for medical concerns.

🙏 **Namaste** 🙏

---

**Happy Profiling!**  
Dosha Profiling System v1.0 | January 2026
