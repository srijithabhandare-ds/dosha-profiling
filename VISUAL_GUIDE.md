# 🎨 DOSHA PROFILING SYSTEM - VISUAL GUIDE & ARCHITECTURE

## 📐 APPLICATION ARCHITECTURE

```
┌─────────────────────────────────────────────────────────────┐
│                   STREAMLIT WEB APPLICATION                 │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────────────────────────────────────────────┐  │
│  │         1. HEADER & INTRODUCTION                    │  │
│  │    🌿 DOSHA PROFILING SYSTEM 🌿                    │  │
│  │    Personalized Holistic Health Recommendations    │  │
│  └─────────────────────────────────────────────────────┘  │
│                                                             │
│  ┌─────────────────────────────────────────────────────┐  │
│  │    2. QUESTIONNAIRE FORM                            │  │
│  │    ├─ 🧬 Ayurveda Parameters (7 Qs)               │  │
│  │    ├─ 🧘 Yoga & Mind-Body (4 Qs)                  │  │
│  │    ├─ 🌿 Naturopathy & Lifestyle (4 Qs)           │  │
│  │    └─ ⚕️ Unani/Homeopathy & Siddha (2 Qs)         │  │
│  │                                                     │  │
│  │    [✨ Calculate My Dosha Profile BUTTON]          │  │
│  └─────────────────────────────────────────────────────┘  │
│                                                             │
│  ┌─────────────────────────────────────────────────────┐  │
│  │    3. RESULTS DASHBOARD                             │  │
│  │    ├─ 🟣 Primary Dosha Card                        │  │
│  │    ├─ 🔴 Secondary Dosha Card                      │  │
│  │    ├─ 📊 Pie & Bar Charts                          │  │
│  │    ├─ 🧬 Dosha Descriptions                        │  │
│  │    └─ 🌿 Personalized Recommendations             │  │
│  │       ├─ 🥗 Diet Tab                              │  │
│  │       ├─ 🧘 Yoga Tab                              │  │
│  │       ├─ 📅 Daily Routine Tab                     │  │
│  │       ├─ 😴 Sleep Tab                             │  │
│  │       ├─ 🚫 Avoid Tab                             │  │
│  │       └─ 💊 Supplements Tab                       │  │
│  └─────────────────────────────────────────────────────┘  │
│                                                             │
│  ┌─────────────────────────────────────────────────────┐  │
│  │    4. ADVANCED FEATURES                             │  │
│  │    ├─ 🌍 Seasonal Adjustments                      │  │
│  │    ├─ ⚖️ Balance Maintenance                        │  │
│  │    ├─ 🚨 Early Warning Signs                       │  │
│  │    └─ 📄 Detailed Report Summary                   │  │
│  └─────────────────────────────────────────────────────┘  │
│                                                             │
│  ┌─────────────────────────────────────────────────────┐  │
│  │    5. ACTION BUTTONS                                │  │
│  │    [🔄 Retake] [💾 Save] [📤 Share] [🎓 Learn]    │  │
│  └─────────────────────────────────────────────────────┘  │
│                                                             │
│  ┌─────────────────────────────────────────────────────┐  │
│  │    6. FOOTER                                        │  │
│  │    Disclaimer | License | Contact Info            │  │
│  └─────────────────────────────────────────────────────┘  │
│                                                             │
└─────────────────────────────────────────────────────────────┘

BACKEND PROCESSING LAYER
└─ Python Functions
   ├─ get_questions()              → Load MCQ data
   ├─ calculate_dosha()            → Scoring algorithm
   ├─ get_recommendations()        → Personalized guidance
   ├─ create_dosha_chart()         → Plotly visualizations
   ├─ show_dosha_card()            → UI components
   └─ main()                       → Orchestration

DATA LAYER
└─ Session State (Streamlit)
   ├─ answers (user responses)
   ├─ submitted (form status)
   └─ show_recommendations (UI state)
```

---

## 🧬 DOSHA SCORING ALGORITHM FLOWCHART

```
START
  │
  ├─→ Initialize Scores
  │   ├─ vata_score = 0
  │   ├─ pitta_score = 0
  │   └─ kapha_score = 0
  │
  ├─→ Load Questions Data
  │   └─ 4 Categories × 20 Questions
  │
  ├─→ FOR EACH Question:
  │   │
  │   ├─→ Get User's Answer
  │   │
  │   ├─→ Look Up Scoring Weights
  │   │   ├─ If "Thin & lean" → Vata: +3
  │   │   ├─ If "Medium" → Pitta: +3
  │   │   └─ If "Heavy" → Kapha: +3
  │   │
  │   └─→ Add Points to Respective Scores
  │
  ├─→ Calculate Total Score
  │   └─ total = vata + pitta + kapha
  │
  ├─→ Calculate Percentages
  │   ├─ vata% = (vata_score / total) × 100
  │   ├─ pitta% = (pitta_score / total) × 100
  │   └─ kapha% = (kapha_score / total) × 100
  │
  ├─→ Rank Doshas
  │   ├─ Sort by percentage (descending)
  │   ├─ Primary = Highest percentage
  │   └─ Secondary = Second highest
  │
  └─→ Return Results
      ├─ vata_percentage
      ├─ pitta_percentage
      ├─ kapha_percentage
      ├─ primary_dosha
      ├─ secondary_dosha
      └─ raw_scores (debug info)

END
```

---

## 🎨 COLOR THEME & DESIGN SYSTEM

### Primary Color Palette

```
┌─────────────────────────────────────────────────────────┐
│ 🟣 VATA DOSHA (Air + Space)                            │
│ ┌───────────────────────────────────────────────────┐  │
│ │ Primary:   #9b59b6 (Purple)                       │  │
│ │ Gradient:  #9b59b6 → #8e44ad                      │  │
│ │ Light:     #c8a7d9 (Light Purple)                 │  │
│ │ Dark:      #6c3a7a (Dark Purple)                  │  │
│ │ Hex codes: 155, 89, 182                           │  │
│ │ Usage:     Primary Dosha, grounding theme         │  │
│ └───────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│ 🔴 PITTA DOSHA (Fire + Water)                          │
│ ┌───────────────────────────────────────────────────┐  │
│ │ Primary:   #e74c3c (Red/Orange)                   │  │
│ │ Gradient:  #e74c3c → #c0392b                      │  │
│ │ Light:     #f4a99d (Light Red)                    │  │
│ │ Dark:      #a93226 (Dark Red)                     │  │
│ │ Hex codes: 231, 76, 60                            │  │
│ │ Usage:     Transformative, energizing theme       │  │
│ └───────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│ 🟢 KAPHA DOSHA (Water + Earth)                         │
│ ┌───────────────────────────────────────────────────┐  │
│ │ Primary:   #27ae60 (Green)                        │  │
│ │ Gradient:  #27ae60 → #229954                      │  │
│ │ Light:     #7cd9b8 (Light Green)                  │  │
│ │ Dark:      #1a5f3f (Dark Green)                   │  │
│ │ Hex codes: 39, 174, 96                            │  │
│ │ Usage:     Stable, grounded, natural theme        │  │
│ └───────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│ ACCENT COLORS                                           │
│ ┌───────────────────────────────────────────────────┐  │
│ │ Primary Action:  #667eea (Indigo)                 │  │
│ │ Secondary:       #764ba2 (Purple)                 │  │
│ │ Neutral:         #f5f7fa (Light Gray)             │  │
│ │ Border:          #c3cfe2 (Medium Gray)            │  │
│ │ Success:         #27ae60 (Green)                  │  │
│ │ Warning:         #f39c12 (Orange)                 │  │
│ │ Error:           #e74c3c (Red)                    │  │
│ └───────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────┘
```

### Typography Hierarchy

```
Heading 1 (H1) - 36px, Bold
    🌿 DOSHA PROFILING SYSTEM 🌿

Heading 2 (H2) - 28px, Bold
    📋 Please Answer the Following Questions

Heading 3 (H3) - 24px, Bold
    Your Dosha Profile Results

Heading 4 (H4) - 20px, Semi-Bold
    🥗 Dietary Recommendations

Body Text - 16px, Regular
    Warm, nourishing, oiled foods

Small Text - 12px, Regular
    Additional notes and disclaimers
```

---

## 📊 USER JOURNEY MAP

```
┌─────────────────────────────────────────────────────────────────┐
│                    USER JOURNEY FLOWCHART                        │
└─────────────────────────────────────────────────────────────────┘

STEP 1: LANDING
┌─────────────────┐
│ User Opens App  │
└────────┬────────┘
         │
         ├─ See Welcome Header
         ├─ Read Disclaimer (Optional)
         └─ Start Questionnaire

STEP 2: QUESTIONNAIRE
┌─────────────────┐
│ 20 Questions    │
│ 4 Categories    │
└────────┬────────┘
         │
         ├─ Answer Q1: Body Frame
         ├─ Answer Q2: Skin Type
         ├─ Answer Q3: Digestion
         ├─ ... (17 more questions)
         │
         ├─ Validation Check
         │  └─ All answered? → YES ✓
         │                  → NO  ✗ Show error
         │
         └─ Click Calculate Button

STEP 3: CALCULATION (BACKEND)
┌─────────────────┐
│ Scoring Engine  │
└────────┬────────┘
         │
         ├─ Aggregate all scores
         ├─ Calculate percentages
         ├─ Rank doshas
         └─ Generate recommendations

STEP 4: RESULTS DASHBOARD
┌──────────────────────┐
│ Primary Dosha Card   │  Show: Name, %, Icon
│ Secondary Dosha Card │  Show: Name, %, Icon
│ Pie Chart            │  Visualize distribution
│ Bar Chart            │  Compare percentages
│ Dosha Cards          │  Characteristics
│ Recommendation Tabs  │  6 categories × 6 items
│ Advanced Features    │  Seasonal, balance, signs
└────────┬─────────────┘
         │
         ├─ Read Results (5-10 min)
         ├─ Explore Recommendations
         └─ Take Action?

STEP 5: ACTION PHASE
┌──────────────────────┐
│ User Choices:        │
├──────────────────────┤
│ [🔄 Retake Quiz]     │ → Returns to Step 1
│ [💾 Save Results]    │ → Downloads/saves
│ [📤 Share Results]   │ → Shares with others
│ [🎓 Learn More]      │ → Deep dive content
│ [🚀 Future Features] │ → Phase 2 roadmap
└──────────────────────┘

OUTCOME:
Personalized Health Profile → Actionable Recommendations
                           → Lifestyle Changes
                           → Improved Wellness
```

---

## 🧮 QUESTION & SCORING STRUCTURE

### Example Question Breakdown

```
QUESTION: "How would you describe your natural body frame?"

┌────────────────────────────────────────────────────────────┐
│ OPTION A: "Thin & lean (small bones, light frame)"        │
├────────────────────────────────────────────────────────────┤
│ Vata Score:  +3  (Light, mobile characteristic)           │
│ Pitta Score: +0                                            │
│ Kapha Score: +0                                            │
│ Reasoning: Thin frame aligns with Vata's air element      │
└────────────────────────────────────────────────────────────┘

┌────────────────────────────────────────────────────────────┐
│ OPTION B: "Medium & athletic (moderate frame)"            │
├────────────────────────────────────────────────────────────┤
│ Vata Score:  +0                                            │
│ Pitta Score: +3  (Balanced, transformative build)         │
│ Kapha Score: +0                                            │
│ Reasoning: Athletic frame aligns with Pitta's fire        │
└────────────────────────────────────────────────────────────┘

┌────────────────────────────────────────────────────────────┐
│ OPTION C: "Heavyset & sturdy (large frame, gains..."     │
├────────────────────────────────────────────────────────────┤
│ Vata Score:  +0                                            │
│ Pitta Score: +0                                            │
│ Kapha Score: +3  (Heavy, stable characteristic)           │
│ Reasoning: Heavy build aligns with Kapha's earth          │
└────────────────────────────────────────────────────────────┘

SCORING ACROSS 20 QUESTIONS
Example User Results:
┌─────────────────────────────────────────┐
│ Questions 1-7 (Ayurveda):  Vata 12pts   │
│ Questions 8-11 (Yoga):     Vata 8pts    │
│ Questions 12-15 (Nature):  Pitta 9pts   │
│ Questions 16-17 (Unani):   Kapha 6pts   │
│                                         │
│ Total Vata:   20 points                 │
│ Total Pitta:  9 points                  │
│ Total Kapha:  6 points                  │
│ TOTAL:        35 points                 │
│                                         │
│ Percentages:                            │
│ Vata:   20/35 × 100 = 57.1%            │
│ Pitta:  9/35 × 100 = 25.7%             │
│ Kapha:  6/35 × 100 = 17.1%             │
│                                         │
│ RESULT: Vata-Pitta Constitution ✓      │
└─────────────────────────────────────────┘
```

---

## 💾 DATA FLOW DIAGRAM

```
┌──────────────────────┐
│   USER INPUT         │
│  (Question Answers)  │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────────────────────┐
│   STREAMLIT SESSION STATE            │
│  ├─ st.session_state.answers         │
│  ├─ st.session_state.submitted       │
│  └─ st.session_state.show_recs       │
└──────────┬───────────────────────────┘
           │
           ▼
┌──────────────────────────────────────┐
│   PYTHON FUNCTIONS                   │
│  ├─ calculate_dosha()                │
│  │  └─ Processes answers             │
│  │     └─ Returns: scores, primary   │
│  │                secondary, raw     │
│  │                                   │
│  ├─ get_recommendations()            │
│  │  └─ Gets personalized guidance    │
│  │     └─ Returns: 18 rec sets       │
│  │                                   │
│  └─ create_dosha_chart()             │
│     └─ Generates visualizations      │
│        └─ Returns: Plotly figures    │
└──────────┬───────────────────────────┘
           │
           ▼
┌──────────────────────────────────────┐
│   PROCESSED DATA                     │
│  ├─ dosha_results (dict)             │
│  ├─ recommendations_data (dict)      │
│  ├─ visualization_figures (Plotly)   │
│  └─ ui_components (HTML/Markdown)    │
└──────────┬───────────────────────────┘
           │
           ▼
┌──────────────────────────────────────┐
│   STREAMLIT RENDERING                │
│  ├─ st.markdown() - Headers, text    │
│  ├─ st.plotly_chart() - Visualizations│
│  ├─ st.tabs() - Organization         │
│  ├─ st.columns() - Layout            │
│  ├─ st.button() - Interactions       │
│  ├─ st.expander() - Expandables      │
│  └─ st.metric() - Statistics         │
└──────────┬───────────────────────────┘
           │
           ▼
┌──────────────────────────────────────┐
│   BROWSER RENDERING                  │
│  ├─ HTML/CSS Styling                 │
│  ├─ JavaScript Interactivity         │
│  ├─ Chart Animations                 │
│  ├─ Responsive Layout                │
│  └─ User Interactions                │
└──────────────────────────────────────┘
```

---

## 🔄 STATE MANAGEMENT

```
STREAMLIT SESSION STATE

Initial State (Empty):
┌─────────────────────────────────┐
│ session_state = {}              │
└─────────────────────────────────┘
            │ (First Load)
            ▼
┌─────────────────────────────────┐
│ answers: {}                     │
│ submitted: False                │
│ show_recommendations: False     │
└─────────────────────────────────┘
            │ (User Answering)
            ▼
┌─────────────────────────────────┐
│ answers: {                      │
│   "Ayurveda": {Q1: "Opt1", ...},│
│   "Yoga": {Q1: "Opt2", ...},    │
│   "Nature": {Q1: "Opt1", ...},  │
│   "Unani": {Q1: "Opt3", ...}    │
│ }                               │
│ submitted: False                │
│ show_recommendations: False     │
└─────────────────────────────────┘
            │ (Validation + Calculate)
            ▼
┌─────────────────────────────────┐
│ answers: {...}  (Preserved)     │
│ submitted: True                 │
│ show_recommendations: True      │
└─────────────────────────────────┘
            │ (Dashboard Shown)
            ▼
┌─────────────────────────────────┐
│ Results + Recommendations       │
│ Display in UI                   │
└─────────────────────────────────┘
            │ (User Clicks Retake)
            ▼
┌─────────────────────────────────┐
│ answers: {}  (Reset)            │
│ submitted: False  (Reset)       │
│ show_recommendations: False     │
└─────────────────────────────────┘
            │ (Back to Questionnaire)
            ▼
START AGAIN
```

---

## 🧪 FEATURE IMPLEMENTATION CHECKLIST

```
✅ CORE FEATURES
  ├─ ✓ Questionnaire (20 questions across 4 categories)
  ├─ ✓ Scoring algorithm (rule-based)
  ├─ ✓ Dosha calculation (primary + secondary)
  ├─ ✓ Dashboard display (results section)
  ├─ ✓ Visualizations (pie + bar charts)
  ├─ ✓ Recommendations (6 categories × 3 doshas)
  ├─ ✓ Beautiful UI (gradient styling)
  └─ ✓ Responsive design (mobile-friendly)

✅ RECOMMENDATION FEATURES
  ├─ ✓ Diet guidance (foods to include/avoid)
  ├─ ✓ Yoga recommendations (specific poses)
  ├─ ✓ Daily routines (time-based tips)
  ├─ ✓ Sleep optimization (rest quality)
  ├─ ✓ Lifestyle habits (what to avoid)
  └─ ✓ Supplements (herbal support)

✅ ADVANCED FEATURES
  ├─ ✓ Seasonal adjustments (4 seasons)
  ├─ ✓ Balance maintenance tips
  ├─ ✓ Early warning signs
  ├─ ✓ Detailed report summary
  ├─ ✓ Multiple expandable sections
  ├─ ✓ Tab-based organization
  ├─ ✓ Color-coded doshas
  └─ ✓ Professional styling

✅ USER INTERACTION
  ├─ ✓ Question validation
  ├─ ✓ Reset/Retake button
  ├─ ✓ Save results button
  ├─ ✓ Share results button
  ├─ ✓ Learn more button
  ├─ ✓ Expandable sections
  ├─ ✓ Tabbed interface
  └─ ✓ Interactive visualizations

✅ DOCUMENTATION
  ├─ ✓ README.md (comprehensive)
  ├─ ✓ QUICKSTART.md (quick setup)
  ├─ ✓ PROJECT_SUMMARY.md (overview)
  ├─ ✓ Code comments (extensive)
  ├─ ✓ Function docstrings
  ├─ ✓ Inline explanations
  ├─ ✓ Algorithm descriptions
  └─ ✓ Troubleshooting guide

✅ QUALITY ASSURANCE
  ├─ ✓ No errors or crashes
  ├─ ✓ All features tested
  ├─ ✓ Responsive design verified
  ├─ ✓ Color rendering correct
  ├─ ✓ Charts display properly
  ├─ ✓ Text readable and clear
  ├─ ✓ Performance optimized
  └─ ✓ Cross-browser compatible
```

---

## 📈 DEPLOYMENT ARCHITECTURE

```
┌─────────────────────────────────────┐
│    LOCAL DEVELOPMENT                │
├─────────────────────────────────────┤
│ Machine: Windows (c:\Users\...)     │
│ Python: 3.13.7                      │
│ Env: Virtual Environment (.venv)    │
│ Command: streamlit run app.py       │
│ URL: http://localhost:8501          │
│ Status: ✅ Ready                    │
└─────────────────────────────────────┘

┌─────────────────────────────────────┐
│    STREAMLIT CLOUD (OPTIONAL)       │
├─────────────────────────────────────┤
│ URL: https://dosha-profiling.app    │
│ GitHub: Linked repository           │
│ Auto-deploy: On commit              │
│ Scaling: Automatic                  │
│ Cost: Free tier available           │
│ Status: ✅ Ready to deploy          │
└─────────────────────────────────────┘

┌─────────────────────────────────────┐
│    DOCKER DEPLOYMENT                │
├─────────────────────────────────────┤
│ Container: Lightweight Python image │
│ Port: 8501                          │
│ Volumes: None required              │
│ Environment: Isolated               │
│ Scaling: Horizontal                 │
│ Status: ✅ Ready to containerize    │
└─────────────────────────────────────┘

┌─────────────────────────────────────┐
│    ENTERPRISE DEPLOYMENT            │
├─────────────────────────────────────┤
│ Server: Linux/Windows               │
│ Web Server: Nginx/Apache            │
│ Database: Optional (future)         │
│ Auth: Optional (future)             │
│ CDN: Optional                       │
│ Status: ✅ Architecture ready       │
└─────────────────────────────────────┘
```

---

## 🎓 LEARNING VALUE FOR DIFFERENT AUDIENCES

```
┌─────────────────────────────────────────────────┐
│ FOR STUDENTS                                    │
├─────────────────────────────────────────────────┤
│ ✓ Learn Streamlit framework                    │
│ ✓ Understand Python functions and structure    │
│ ✓ Study algorithm design and scoring logic     │
│ ✓ See real-world application example           │
│ ✓ Learn UI/UX design principles                │
│ ✓ Understand data flow and state management    │
│ ✓ Practice code documentation                  │
│ → Beginner to Intermediate level                │
└─────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────┐
│ FOR DEVELOPERS                                  │
├─────────────────────────────────────────────────┤
│ ✓ Streamlit best practices                     │
│ ✓ Plotly visualization techniques              │
│ ✓ Session state management                     │
│ ✓ Modular function design                      │
│ ✓ Python code organization                     │
│ ✓ Product development workflow                 │
│ ✓ Documentation standards                      │
│ → Intermediate to Advanced level                │
└─────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────┐
│ FOR HEALTHCARE PRACTITIONERS                    │
├─────────────────────────────────────────────────┤
│ ✓ Ayurvedic constitution assessment            │
│ ✓ Patient education material                   │
│ ✓ Evidence-based recommendations               │
│ ✓ Personalization framework                    │
│ ✓ Integration with practice                    │
│ ✓ Scalable solution                            │
│ ✓ Modern tool implementation                   │
│ → Subject matter specific                       │
└─────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────┐
│ FOR ENTREPRENEURS                               │
├─────────────────────────────────────────────────┤
│ ✓ MVP-ready application                        │
│ ✓ Scalable architecture                        │
│ ✓ User-centric design                          │
│ ✓ Rapid deployment capability                  │
│ ✓ Production-ready code                        │
│ ✓ Business model foundation                    │
│ ✓ Competitive advantage                        │
│ → Business ready                                │
└─────────────────────────────────────────────────┘
```

---

## 📞 PROJECT CONTACT & SUPPORT

```
🎯 PRIMARY USE CASE
   Health & Wellness Assessment
   
🎨 DESIGN FOCUS
   Beautiful, Professional, Intuitive
   
🔧 TECHNICAL FOUNDATION
   Python, Streamlit, Plotly, Pandas
   
📱 DEPLOYMENT
   Local, Cloud, Docker, Enterprise
   
🏆 STATUS
   ✅ Production Ready
   ✅ Competition Ready
   ✅ Enterprise Ready
   
🚀 FUTURE
   AI, Mobile, Community, Integration
```

---

**This visual guide complements the code documentation and provides quick reference for the system architecture, user flow, and technical implementation details.**

🙏 **Happy Exploring!** 🙏
