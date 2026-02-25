"""
🌿 PERSONALIZED DOSHA PROFILING & HOLISTIC HEALTH RECOMMENDATION SYSTEM 🌿
========================================================================
A comprehensive Ayurvedic wellness assessment tool with:
- Login & Authentication System
- Enhanced Color Themes
- PDF Report Generation
- Social Sharing Features
- Beautiful UI/UX Design

Built with Streamlit | Python | Pandas | Plotly | ReportLab
Author: Ayurveda Health Tech
Version: 2.0 (Enhanced)
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
import base64
from io import BytesIO
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.pdfgen import canvas
import qrcode
import os

# ============================================================================
# 🎨 PAGE CONFIG & ENHANCED STYLING
# ============================================================================

st.set_page_config(
    page_title="🧘 Dosha Profiling System v2.0",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================================
# 🔐 LOGIN SYSTEM WITH SESSION MANAGEMENT
# ============================================================================

class AuthenticationSystem:
    """Complete authentication system with user management."""
    
    def __init__(self, users_db=None):
        """Initialize authentication with demo users."""
        if users_db is None:
            self.users_database = {
                "demo@dosha.com": {"password": "demo123", "name": "Demo User"},
                "test@dosha.com": {"password": "test123", "name": "Test User"},
                "user@dosha.com": {"password": "user123", "name": "Ayurveda Enthusiast"},
            }
        else:
            self.users_database = users_db
    
    def register_user(self, email, password, name):
        """Register a new user."""
        if email in self.users_database:
            return False, "Email already registered!"
        self.users_database[email] = {"password": password, "name": name}
        return True, "Registration successful!"
    
    def authenticate(self, email, password):
        """Authenticate user with email and password."""
        if email not in self.users_database:
            return False, "Email not found!"
        if self.users_database[email]["password"] != password:
            return False, "Incorrect password!"
        return True, self.users_database[email]["name"]
    
    def get_user_info(self, email):
        """Get user information."""
        return self.users_database.get(email, None)

# Initialize session states
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.user_email = None
    st.session_state.user_name = None
    st.session_state.answers = {}
    st.session_state.submitted = False
    st.session_state.show_recommendations = False
    st.session_state.theme = "ayurveda_dark"

# Initialize users database (always available, persists across reruns)
if "users_db" not in st.session_state:
    st.session_state.users_db = {
        "demo@dosha.com": {"password": "demo123", "name": "Demo User"},
        "test@dosha.com": {"password": "test123", "name": "Test User"},
        "user@dosha.com": {"password": "user123", "name": "Ayurveda Enthusiast"},
    }

# Initialize authentication with persistent session state database
auth_system = AuthenticationSystem(st.session_state.users_db)

# ============================================================================
# 🎨 ENHANCED THEME SYSTEM
# ============================================================================

THEMES = {
    "ayurveda_dark": {
        "name": "🌿 Ayurveda Dark",
        "bg_gradient": "linear-gradient(135deg, #1a1a2e 0%, #16213e 100%)",
        "primary": "#667eea",
        "secondary": "#764ba2",
        "text_color": "#ffffff",
        "card_bg": "rgba(102, 126, 234, 0.1)",
        "vata": "#9b59b6",
        "pitta": "#e74c3c",
        "kapha": "#27ae60",
    },
    "sunrise": {
        "name": "🌅 Sunrise",
        "bg_gradient": "linear-gradient(135deg, #ff6b6b 0%, #feca57 50%, #48dbfb 100%)",
        "primary": "#ff6b6b",
        "secondary": "#ee5a6f",
        "text_color": "#1a1a2e",
        "card_bg": "rgba(255, 107, 107, 0.1)",
        "vata": "#667eea",
        "pitta": "#ee5a6f",
        "kapha": "#feca57",
    },
    "ocean": {
        "name": "🌊 Ocean",
        "bg_gradient": "linear-gradient(135deg, #0f2027 0%, #203a43 50%, #2c5364 100%)",
        "primary": "#48dbfb",
        "secondary": "#0abde3",
        "text_color": "#ffffff",
        "card_bg": "rgba(72, 219, 251, 0.1)",
        "vata": "#0abde3",
        "pitta": "#ff9ff3",
        "kapha": "#54a0ff",
    },
    "forest": {
        "name": "🌲 Forest",
        "bg_gradient": "linear-gradient(135deg, #134e5e 0%, #71b280 100%)",
        "primary": "#27ae60",
        "secondary": "#2ecc71",
        "text_color": "#ffffff",
        "card_bg": "rgba(39, 174, 96, 0.1)",
        "vata": "#9b59b6",
        "pitta": "#e67e22",
        "kapha": "#27ae60",
    },
    "sunset": {
        "name": "🌅 Sunset",
        "bg_gradient": "linear-gradient(135deg, #ff6348 0%, #ffa502 50%, #2a2a2a 100%)",
        "primary": "#ff6348",
        "secondary": "#ffa502",
        "text_color": "#ffffff",
        "card_bg": "rgba(255, 99, 72, 0.1)",
        "vata": "#9b59b6",
        "pitta": "#e74c3c",
        "kapha": "#27ae60",
    },
    "lavender": {
        "name": "💜 Lavender",
        "bg_gradient": "linear-gradient(135deg, #667eea 0%, #764ba2 100%)",
        "primary": "#667eea",
        "secondary": "#764ba2",
        "text_color": "#ffffff",
        "card_bg": "rgba(102, 126, 234, 0.15)",
        "vata": "#9b59b6",
        "pitta": "#e74c3c",
        "kapha": "#27ae60",
    }
}

def apply_theme(theme_name):
    """Apply selected theme styling to the app."""
    theme = THEMES.get(theme_name, THEMES["ayurveda_dark"])
    
    css = f"""
    <style>
    /* ========== ANIMATIONS ========== */
    @keyframes fadeIn {{
        from {{ opacity: 0; }}
        to {{ opacity: 1; }}
    }}
    
    @keyframes slideInDown {{
        from {{
            opacity: 0;
            transform: translateY(-30px);
        }}
        to {{
            opacity: 1;
            transform: translateY(0);
        }}
    }}
    
    @keyframes slideInUp {{
        from {{
            opacity: 0;
            transform: translateY(30px);
        }}
        to {{
            opacity: 1;
            transform: translateY(0);
        }}
    }}
    
    @keyframes pulse {{
        0%, 100% {{ transform: scale(1); }}
        50% {{ transform: scale(1.05); }}
    }}
    
    @keyframes glow {{
        0% {{ box-shadow: 0 0 5px rgba(255,255,255,0.3); }}
        50% {{ box-shadow: 0 0 15px rgba(255,255,255,0.6); }}
        100% {{ box-shadow: 0 0 5px rgba(255,255,255,0.3); }}
    }}
    
    /* Animal animations */
    @keyframes floatLeft {{
        0% {{
            left: -50px;
            opacity: 0.3;
        }}
        50% {{
            opacity: 0.6;
        }}
        100% {{
            left: 100vw;
            opacity: 0.3;
        }}
    }}
    
    @keyframes floatRight {{
        0% {{
            right: -50px;
            opacity: 0.3;
        }}
        50% {{
            opacity: 0.6;
        }}
        100% {{
            right: 100vw;
            opacity: 0.3;
        }}
    }}
    
    /* Advanced animations for main app */
    @keyframes slideInLeft {{
        from {{
            opacity: 0;
            transform: translateX(-50px);
        }}
        to {{
            opacity: 1;
            transform: translateX(0);
        }}
    }}
    
    @keyframes slideInRight {{
        from {{
            opacity: 0;
            transform: translateX(50px);
        }}
        to {{
            opacity: 1;
            transform: translateX(0);
        }}
    }}
    
    @keyframes scaleIn {{
        from {{
            opacity: 0;
            transform: scale(0.9);
        }}
        to {{
            opacity: 1;
            transform: scale(1);
        }}
    }}
    
    @keyframes shimmer {{
        0% {{
            background-position: -1000px 0;
        }}
        100% {{
            background-position: 1000px 0;
        }}
    }}
    
    @keyframes float {{
        0%, 100% {{
            transform: translateY(0px);
        }}
        50% {{
            transform: translateY(-10px);
        }}
    }}
    
    @keyframes rotate {{
        0% {{ transform: rotate(0deg); }}
        100% {{ transform: rotate(360deg); }}
    }}
    
    @keyframes lineExpand {{
        from {{
            width: 0;
        }}
        to {{
            width: 100%;
        }}
    }}
    
    /* Loading spinner */
    @keyframes spin {{
        from {{ transform: rotate(0deg); }}
        to {{ transform: rotate(360deg); }}
    }}
    
    .spinner {{
        display: inline-block;
        width: 30px;
        height: 30px;
        border: 3px solid rgba(255,255,255,0.3);
        border-radius: 50%;
        border-top-color: white;
        animation: spin 0.8s linear infinite;
    }}
    
    /* Advanced card animations */
    .advanced-card {{
        animation: slideInUp 0.5s ease-out, float 3s ease-in-out infinite;
        animation-delay: 0s, 0.5s;
    }}
    
    .card-hover:hover {{
        transform: translateY(-8px) scale(1.02);
        box-shadow: 0 20px 50px rgba(0,0,0,0.4);
    }}
    
    /* Progress bar animation */
    .progress-bar-animated {{
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.3), transparent);
        background-size: 200% 100%;
        animation: shimmer 2s infinite;
    }}
    
    /* Question card animation */
    .question-card {{
        animation: slideInUp 0.4s ease-out;
        border-left: 5px solid;
        border-image: linear-gradient(135deg, #667eea 0%, #764ba2 100%) 1;
    }}
    
    /* Result card animations */
    .result-card {{
        animation: scaleIn 0.5s cubic-bezier(0.34, 1.56, 0.64, 1);
    }}
    
    /* Enhanced section animations */
    .section-divider {{
        height: 3px;
        background: linear-gradient(90deg, transparent, white, transparent);
        margin: 20px 0;
        animation: lineExpand 0.8s ease-out;
    }}
    
    /* Main background */
    .main {{
        background: {theme['bg_gradient']};
        animation: fadeIn 1s ease-in;
    }}
    
    /* Streamlit elements */
    .stApp {{
        background: {theme['bg_gradient']};
    }}
    
    /* Login container animation */
    .login-container {{
        animation: slideInDown 0.6s ease-out;
    }}
    
    /* Cards */
    .metric-card {{
        background: linear-gradient(135deg, {theme['primary']} 0%, {theme['secondary']} 100%);
        padding: 20px;
        border-radius: 15px;
        color: {theme['text_color']} !important;
        text-align: center;
        box-shadow: 0 10px 30px rgba(0,0,0,0.3);
        margin: 10px 0;
        transition: all 0.3s ease;
    }}
    
    .metric-card:hover {{
        transform: translateY(-5px);
        box-shadow: 0 15px 40px rgba(0,0,0,0.4);
    }}
    
    /* Dosha cards */
    .vata-card {{
        background: linear-gradient(135deg, {theme['vata']} 0%, {theme['vata']}dd 100%);
        padding: 20px;
        border-radius: 15px;
        color: white !important;
        box-shadow: 0 10px 30px rgba(155, 89, 182, 0.4);
        transition: all 0.3s ease;
    }}
    
    .pitta-card {{
        background: linear-gradient(135deg, {theme['pitta']} 0%, {theme['pitta']}dd 100%);
        padding: 20px;
        border-radius: 15px;
        color: white !important;
        box-shadow: 0 10px 30px rgba(231, 76, 60, 0.4);
        transition: all 0.3s ease;
    }}
    
    .kapha-card {{
        background: linear-gradient(135deg, {theme['kapha']} 0%, {theme['kapha']}dd 100%);
        padding: 20px;
        border-radius: 15px;
        color: white !important;
        box-shadow: 0 10px 30px rgba(39, 174, 96, 0.4);
        transition: all 0.3s ease;
    }}
    
    /* Buttons */
    .stButton > button {{
        background: linear-gradient(135deg, {theme['primary']} 0%, {theme['secondary']} 100%) !important;
        color: white !important;
        font-weight: bold !important;
        border-radius: 10px !important;
        padding: 12px 30px !important;
        border: none !important;
        transition: all 0.3s ease !important;
        animation: slideInUp 0.5s ease-out;
    }}
    
    .stButton > button:hover {{
        transform: translateY(-2px) !important;
        box-shadow: 0 10px 20px rgba(0,0,0,0.3) !important;
        animation: glow 1.5s ease-in-out infinite !important;
    }}
    
    .stButton > button:active {{
        transform: translateY(0) !important;
    }}
    
    /* Text input fields */
    .stTextInput > div > div > input {{
        background-color: rgba(0,0,0,0.3) !important;
        color: #ffffff !important;
        border: 2px solid {theme['primary']} !important;
        border-radius: 10px !important;
        font-size: 16px !important;
        font-weight: 500 !important;
        padding: 12px 15px !important;
        transition: all 0.3s ease !important;
    }}
    
    .stTextInput > div > div > input:focus {{
        background-color: rgba(0,0,0,0.5) !important;
        border-color: {theme['secondary']} !important;
        box-shadow: 0 0 20px rgba({theme['primary']}, 0.5) !important;
        color: #ffffff !important;
    }}
    
    .stTextInput > div > div > input::placeholder {{
        color: rgba(255,255,255,0.8) !important;
    }}
    
    .stTextInput label {{
        color: #ffffff !important;
        font-weight: 500 !important;
    }}
    
    /* Selectbox */
    .stSelectbox > div > div > select {{
        color: #ffffff !important;
        background-color: rgba(0,0,0,0.3) !important;
        border: 2px solid {theme['primary']} !important;
        border-radius: 10px !important;
        padding: 12px 15px !important;
        font-weight: 500 !important;
        transition: all 0.3s ease !important;
    }}
    
    .stSelectbox > div > div > select:focus {{
        background-color: rgba(0,0,0,0.5) !important;
        border-color: {theme['secondary']} !important;
        color: #ffffff !important;
    }}
    
    .stSelectbox > div > div > select option {{
        color: #ffffff !important;
        background-color: #1a1a2e !important;
    }}
    
    .stSelectbox label {{
        color: #ffffff !important;
        font-weight: 500 !important;
    }}
    
    .stSelectbox {{
        color: #ffffff !important;
    }}
    
    /* Header */
    h1, h2, h3, h4, h5, h6 {{
        color: {theme['text_color']} !important;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        animation: slideInDown 0.5s ease-out;
    }}
    
    /* Text */
    p, span, label {{
        color: {theme['text_color']} !important;
    }}
    
    /* Markdown text */
    .stMarkdown {{
        color: {theme['text_color']} !important;
    }}
    
    /* Expander */
    .streamlit-expanderHeader {{
        background-color: {theme['card_bg']};
        border-radius: 10px;
        transition: all 0.3s ease;
    }}
    
    .streamlit-expanderHeader:hover {{
        box-shadow: 0 5px 15px rgba(0,0,0,0.2);
    }}
    
    /* Tabs */
    .stTabs {{
        color: {theme['text_color']} !important;
    }}
    
    .stTabs [data-baseweb="tab-list"] button {{
        color: {theme['text_color']} !important;
        transition: all 0.3s ease;
    }}
    
    /* Radio buttons */
    .stRadio {{
        color: {theme['text_color']} !important;
    }}
    
    /* Success/Error/Warning messages */
    .stSuccess, .stError, .stWarning, .stInfo {{
        border-radius: 10px;
        animation: slideInUp 0.3s ease-out;
    }}
    
    /* Tabs animation */
    [data-baseweb="tab"] {{
        animation: fadeIn 0.3s ease-in;
    }}
    
    /* Medical animations */
    @keyframes medicalFloat {{
        0% {{
            left: -100px;
            top: 10%;
            opacity: 0.4;
        }}
        50% {{
            opacity: 0.7;
        }}
        100% {{
            left: 110vw;
            top: 10%;
            opacity: 0.4;
        }}
    }}
    
    @keyframes medicalFloatDown {{
        0% {{
            left: -100px;
            top: 50%;
            opacity: 0.4;
        }}
        50% {{
            opacity: 0.7;
        }}
        100% {{
            left: 110vw;
            top: 50%;
            opacity: 0.4;
        }}
    }}
    
    @keyframes medicalFloatUp {{
        0% {{
            left: 110vw;
            top: 80%;
            opacity: 0.4;
        }}
        50% {{
            opacity: 0.7;
        }}
        100% {{
            left: -100px;
            top: 80%;
            opacity: 0.4;
        }}
    }}
    
    @keyframes rotate-slow {{
        0% {{ transform: rotate(0deg); }}
        100% {{ transform: rotate(360deg); }}
    }}
    
    .medical-element {{
        position: fixed;
        font-size: 3em;
        z-index: 0;
        pointer-events: none;
        filter: drop-shadow(0 2px 4px rgba(0,0,0,0.3));
    }}
    
    .medical-1 {{ animation: medicalFloat 18s linear infinite; }}
    .medical-2 {{ animation: medicalFloatDown 20s linear infinite 2s; }}
    .medical-3 {{ animation: medicalFloatUp 22s linear infinite 4s; }}
    .medical-4 {{ animation: medicalFloat 19s linear infinite 1s; }}
    .medical-5 {{ animation: medicalFloatDown 21s linear infinite 3s; }}
    .medical-6 {{ animation: medicalFloatUp 23s linear infinite 5s; }}
    .medical-7 {{ animation: medicalFloat 20s linear infinite 2.5s; }}
    .medical-8 {{ animation: medicalFloatDown 18s linear infinite 1.5s; }}
    
    /* Enhanced Login Container */
    .login-form-container {{
        background: rgba(26, 26, 46, 0.8);
        border: 2px solid rgba(102, 126, 234, 0.3);
        border-radius: 20px;
        padding: 30px;
        backdrop-filter: blur(10px);
        box-shadow: 0 20px 60px rgba(0, 0, 0, 0.5);
        animation: slideInUp 0.6s ease-out;
    }}
    
    /* Enhanced Input Fields */
    .stTextInput > div > div > input {{
        background-color: rgba(0, 0, 0, 0.4) !important;
        color: #ffffff !important;
        border: 2px solid rgba(102, 126, 234, 0.5) !important;
        border-radius: 12px !important;
        font-size: 15px !important;
        font-weight: 500 !important;
        padding: 14px 16px !important;
        transition: all 0.3s ease !important;
        backdrop-filter: blur(5px) !important;
    }}
    
    .stTextInput > div > div > input:focus {{
        background-color: rgba(0, 0, 0, 0.6) !important;
        border-color: rgba(102, 126, 234, 0.9) !important;
        box-shadow: 0 0 20px rgba(102, 126, 234, 0.6) !important;
        color: #ffffff !important;
    }}
    
    .stTextInput > div > div > input::placeholder {{
        color: rgba(255, 255, 255, 0.7) !important;
    }}
    
    .stTextInput label {{
        color: #ffffff !important;
        font-weight: 600 !important;
        font-size: 14px !important;
        letter-spacing: 0.5px !important;
    }}
    
    /* Enhanced Buttons */
    .stButton > button {{
        background: linear-gradient(135deg, rgba(102, 126, 234, 0.9) 0%, rgba(118, 75, 162, 0.9) 100%) !important;
        color: white !important;
        font-weight: 700 !important;
        border-radius: 12px !important;
        padding: 14px 30px !important;
        border: 2px solid rgba(102, 126, 234, 0.5) !important;
        transition: all 0.3s ease !important;
        animation: slideInUp 0.5s ease-out;
        letter-spacing: 0.5px !important;
    }}
    
    .stButton > button:hover {{
        transform: translateY(-3px) !important;
        box-shadow: 0 15px 35px rgba(102, 126, 234, 0.4) !important;
        background: linear-gradient(135deg, rgba(102, 126, 234, 1) 0%, rgba(118, 75, 162, 1) 100%) !important;
        border-color: rgba(102, 126, 234, 0.8) !important;
    }}
    
    .stButton > button:active {{
        transform: translateY(-1px) !important;
    }}
    
    /* Tabs styling */
    .stTabs [data-baseweb="tab-list"] {{
        background-color: rgba(0, 0, 0, 0.2) !important;
        border-radius: 12px !important;
        padding: 5px !important;
        border: 2px solid rgba(102, 126, 234, 0.2) !important;
    }}
    
    .stTabs [data-baseweb="tab-list"] button {{
        background-color: transparent !important;
        color: rgba(255, 255, 255, 0.7) !important;
        border-radius: 10px !important;
        transition: all 0.3s ease !important;
        font-weight: 600 !important;
        margin: 3px !important;
    }}
    
    .stTabs [data-baseweb="tab-list"] button[aria-selected="true"] {{
        background: linear-gradient(135deg, rgba(102, 126, 234, 0.6) 0%, rgba(118, 75, 162, 0.6) 100%) !important;
        color: white !important;
        box-shadow: 0 5px 15px rgba(102, 126, 234, 0.3) !important;
    }}
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

# ============================================================================
# 📄 PDF GENERATION SYSTEM
# ============================================================================

def generate_pdf_report(user_name, dosha_results, recommendations_data):
    """Generate comprehensive PDF report with dosha profile and recommendations."""
    
    try:
        # Create PDF
        pdf_buffer = BytesIO()
        doc = SimpleDocTemplate(
            pdf_buffer,
            pagesize=letter,
            rightMargin=0.5*inch,
            leftMargin=0.5*inch,
            topMargin=0.75*inch,
            bottomMargin=0.5*inch
        )
        
        # Container for PDF elements
        elements = []
        
        # Define styles
        styles = getSampleStyleSheet()
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#667eea'),
            spaceAfter=30,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold'
        )
        
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontSize=16,
            textColor=colors.HexColor('#764ba2'),
            spaceAfter=12,
            spaceBefore=12,
            fontName='Helvetica-Bold'
        )
        
        normal_style = ParagraphStyle(
            'CustomNormal',
            parent=styles['Normal'],
            fontSize=11,
            spaceAfter=8,
            alignment=TA_LEFT
        )
        
        # Title
        elements.append(Paragraph(
            "🌿 DOSHA PROFILING & WELLNESS REPORT 🌿",
            title_style
        ))
        
        elements.append(Spacer(1, 0.2*inch))
        
        # User info
        user_info = f"<b>Name:</b> {user_name} | <b>Generated:</b> {datetime.now().strftime('%B %d, %Y')}"
        elements.append(Paragraph(user_info, normal_style))
        elements.append(Spacer(1, 0.3*inch))
        
        # Dosha Results
        elements.append(Paragraph("DOSHA CONSTITUTION ANALYSIS", heading_style))
        
        primary_dosha = dosha_results['primary']
        secondary_dosha = dosha_results['secondary']
        
        dosha_info = f"""
        <b>Primary Dosha:</b> {primary_dosha} ({dosha_results['vata' if primary_dosha.lower() == 'vata' else 'pitta' if primary_dosha.lower() == 'pitta' else 'kapha']:.1f}%)<br/>
        <b>Secondary Dosha:</b> {secondary_dosha} ({dosha_results['kapha' if secondary_dosha.lower() == 'kapha' else 'pitta' if secondary_dosha.lower() == 'pitta' else 'vata']:.1f}%)<br/>
        <b>Assessment Date:</b> {datetime.now().strftime('%B %d, %Y')}
        """
        elements.append(Paragraph(dosha_info, normal_style))
        elements.append(Spacer(1, 0.2*inch))
        
        # Primary dosha details
        primary_rec = recommendations_data[primary_dosha]
        elements.append(Paragraph(f"PRIMARY DOSHA: {primary_dosha}", heading_style))
        
        elements.append(Paragraph("<b>Description:</b>", normal_style))
        elements.append(Paragraph(primary_rec['description'], normal_style))
        elements.append(Spacer(1, 0.1*inch))
        
        # Diet recommendations
        elements.append(Paragraph("<b>🥗 Dietary Recommendations:</b>", normal_style))
        diet_text = "<br/>".join([f"• {item}" for item in primary_rec['diet'][:5]])
        elements.append(Paragraph(diet_text, normal_style))
        elements.append(Spacer(1, 0.15*inch))
        
        # Yoga recommendations
        elements.append(Paragraph("<b>🧘 Recommended Yoga Poses:</b>", normal_style))
        yoga_text = "<br/>".join([f"• {item}" for item in primary_rec['yoga_poses'][:4]])
        elements.append(Paragraph(yoga_text, normal_style))
        elements.append(Spacer(1, 0.15*inch))
        
        # Daily routine
        elements.append(Paragraph("<b>📅 Daily Routine Tips:</b>", normal_style))
        routine_text = "<br/>".join([f"• {item}" for item in primary_rec['daily_routine'][:5]])
        elements.append(Paragraph(routine_text, normal_style))
        elements.append(Spacer(1, 0.15*inch))
        
        # Sleep advice
        elements.append(Paragraph("<b>😴 Sleep & Rest Advice:</b>", normal_style))
        sleep_text = "<br/>".join([f"• {item}" for item in primary_rec['sleep_advice'][:4]])
        elements.append(Paragraph(sleep_text, normal_style))
        elements.append(Spacer(1, 0.15*inch))
        
        # Page break for more content
        elements.append(PageBreak())
        
        # Imbalance signs
        elements.append(Paragraph("EARLY WARNING SIGNS OF IMBALANCE", heading_style))
        imbalance_text = "<br/>".join([f"• {item}" for item in primary_rec['imbalance_signs']])
        elements.append(Paragraph(imbalance_text, normal_style))
        elements.append(Spacer(1, 0.2*inch))
        
        # Habits to avoid
        elements.append(Paragraph("HABITS TO AVOID", heading_style))
        avoid_text = "<br/>".join([f"• {item}" for item in primary_rec['avoid']])
        elements.append(Paragraph(avoid_text, normal_style))
        elements.append(Spacer(1, 0.2*inch))
        
        # Supplements
        elements.append(Paragraph("RECOMMENDED SUPPLEMENTS", heading_style))
        supp_text = "<br/>".join([f"• {item}" for item in primary_rec['supplements']])
        elements.append(Paragraph(supp_text, normal_style))
        elements.append(Spacer(1, 0.3*inch))
        
        # Disclaimer
        elements.append(Spacer(1, 0.2*inch))
        disclaimer_style = ParagraphStyle(
            'Disclaimer',
            parent=styles['Normal'],
            fontSize=9,
            textColor=colors.grey,
            alignment=TA_CENTER
        )
        elements.append(Paragraph(
            "<b>⚠️ DISCLAIMER:</b> This report is for educational purposes only and is not a medical diagnosis. "
            "Please consult qualified healthcare professionals for medical advice.",
            disclaimer_style
        ))
        
        # Build PDF
        doc.build(elements)
        pdf_buffer.seek(0)
        return pdf_buffer
        
    except Exception as e:
        st.error(f"Error generating PDF: {str(e)}")
        return None

# ============================================================================
# 🔗 SHARING SYSTEM
# ============================================================================

def generate_share_text(primary_dosha, secondary_dosha, vata_pct, pitta_pct, kapha_pct):
    """Generate shareable text for social media."""
    
    share_text = f"""
🌿 I just discovered my Dosha Constitution! 🌿

Primary Dosha: {primary_dosha} ({vata_pct if primary_dosha == 'Vata' else pitta_pct if primary_dosha == 'Pitta' else kapha_pct:.1f}%)
Secondary Dosha: {secondary_dosha}

Discover YOUR unique Ayurvedic constitution at:
🧘 Dosha Profiling System v2.0

#Ayurveda #DoshaBalance #Wellness #Holistic #AyurvedicHealth
"""
    return share_text

def create_shareable_link(dosha_data):
    """Create a shareable link/QR code."""
    try:
        # Create QR code
        qr = qrcode.QRCode(version=1, box_size=10, border=5)
        qr.add_data(f"Dosha: {dosha_data['primary']} | {dosha_data['vata']:.1f}%")
        qr.make(fit=True)
        
        # Convert to image
        img = qr.make_image(fill_color="black", back_color="white")
        return img
    except Exception as e:
        st.error(f"Error creating QR code: {str(e)}")
        return None

# ============================================================================
# 📋 DOSHA QUESTIONNAIRE DATA
# ============================================================================

def get_questions():
    """Returns comprehensive questionnaire for Dosha profiling."""
    
    questions = {
        "🧬 AYURVEDA PARAMETERS": {
            "Body Frame": {
                "question": "How would you describe your natural body frame?",
                "options": {
                    "Thin & lean (small bones, light frame)": {"vata": 3, "pitta": 0, "kapha": 0},
                    "Medium & athletic (moderate frame)": {"vata": 0, "pitta": 3, "kapha": 0},
                    "Heavyset & sturdy (large frame, gains weight easily)": {"vata": 0, "pitta": 0, "kapha": 3},
                }
            },
            "Skin Type": {
                "question": "What is your typical skin type?",
                "options": {
                    "Dry, thin, cool to touch": {"vata": 3, "pitta": 0, "kapha": 0},
                    "Warm, oily, sensitive to sun": {"vata": 0, "pitta": 3, "kapha": 0},
                    "Thick, oily, pale, cool": {"vata": 0, "pitta": 0, "kapha": 3},
                }
            },
            "Digestion": {
                "question": "How is your digestive system?",
                "options": {
                    "Irregular, bloating, gas issues": {"vata": 3, "pitta": 0, "kapha": 0},
                    "Strong but gets upset with heavy foods": {"vata": 0, "pitta": 3, "kapha": 0},
                    "Slow, sluggish, takes time to digest": {"vata": 0, "pitta": 0, "kapha": 3},
                }
            },
            "Appetite": {
                "question": "What is your appetite level?",
                "options": {
                    "Variable, skip meals easily": {"vata": 3, "pitta": 0, "kapha": 0},
                    "Strong, get irritable if hungry": {"vata": 0, "pitta": 3, "kapha": 0},
                    "Steady but low, content with less": {"vata": 0, "pitta": 0, "kapha": 3},
                }
            },
            "Sleep Pattern": {
                "question": "Describe your sleep pattern:",
                "options": {
                    "Light sleeper, wake often, need blanket": {"vata": 3, "pitta": 0, "kapha": 0},
                    "Medium sleeper, wake if too hot": {"vata": 0, "pitta": 3, "kapha": 0},
                    "Deep sleeper, heavy, sleep long hours": {"vata": 0, "pitta": 0, "kapha": 3},
                }
            },
            "Body Temperature": {
                "question": "How is your body temperature?",
                "options": {
                    "Cold hands/feet, prefer warm environments": {"vata": 3, "pitta": 0, "kapha": 0},
                    "Run hot, prefer cool environments": {"vata": 0, "pitta": 3, "kapha": 0},
                    "Moderate, tolerant to temperature changes": {"vata": 0, "pitta": 0, "kapha": 3},
                }
            },
            "Stress Handling": {
                "question": "How do you typically handle stress?",
                "options": {
                    "Get anxious, worried, scattered": {"vata": 3, "pitta": 0, "kapha": 0},
                    "Get irritable, angry, frustrated": {"vata": 0, "pitta": 3, "kapha": 0},
                    "Withdraw, become lethargic": {"vata": 0, "pitta": 0, "kapha": 3},
                }
            },
        },
        
        "🧘 YOGA & MIND-BODY PARAMETERS": {
            "Flexibility": {
                "question": "Your natural flexibility level is:",
                "options": {
                    "Very flexible but lack stability": {"vata": 3, "pitta": 0, "kapha": 0},
                    "Moderate, good balance of flexibility": {"vata": 0, "pitta": 3, "kapha": 0},
                    "Less flexible, strong and stable": {"vata": 0, "pitta": 0, "kapha": 3},
                }
            },
            "Breathing Pattern": {
                "question": "Your natural breathing pattern is:",
                "options": {
                    "Shallow, fast, easily hyperventilates": {"vata": 3, "pitta": 0, "kapha": 0},
                    "Normal, steady rhythm": {"vata": 0, "pitta": 3, "kapha": 0},
                    "Deep but slow, holds breath easily": {"vata": 0, "pitta": 0, "kapha": 3},
                }
            },
            "Energy Level": {
                "question": "Your energy level throughout the day:",
                "options": {
                    "Fluctuates, bursts followed by fatigue": {"vata": 3, "pitta": 0, "kapha": 0},
                    "Consistent high energy, goal-oriented": {"vata": 0, "pitta": 3, "kapha": 0},
                    "Steady but lower, needs motivation": {"vata": 0, "pitta": 0, "kapha": 3},
                }
            },
            "Mental State": {
                "question": "Your typical mental state is:",
                "options": {
                    "Creative but restless, racing thoughts": {"vata": 3, "pitta": 0, "kapha": 0},
                    "Sharp, focused, intense concentration": {"vata": 0, "pitta": 3, "kapha": 0},
                    "Calm, steady, slow to change": {"vata": 0, "pitta": 0, "kapha": 3},
                }
            },
        },
        
        "🌿 NATUROPATHY & LIFESTYLE": {
            "Diet Preference": {
                "question": "Your diet preference:",
                "options": {
                    "Light foods, salads, prefer raw": {"vata": 2, "pitta": 0, "kapha": 0},
                    "Balanced diet, moderate portions": {"vata": 0, "pitta": 2, "kapha": 0},
                    "Heavy, warm, cooked foods": {"vata": 0, "pitta": 0, "kapha": 2},
                }
            },
            "Water Intake": {
                "question": "Your typical daily water intake:",
                "options": {
                    "Low, don't drink much": {"vata": 3, "pitta": 0, "kapha": 0},
                    "Moderate, drink regularly": {"vata": 0, "pitta": 2, "kapha": 0},
                    "High, love water": {"vata": 0, "pitta": 0, "kapha": 2},
                }
            },
            "Physical Activity": {
                "question": "Your physical activity level:",
                "options": {
                    "Sporadic, do intense bursts": {"vata": 3, "pitta": 0, "kapha": 0},
                    "Regular exercise, competitive": {"vata": 0, "pitta": 3, "kapha": 0},
                    "Low, prefer gentle activities": {"vata": 0, "pitta": 0, "kapha": 3},
                }
            },
            "Nature Exposure": {
                "question": "Your connection with nature:",
                "options": {
                    "Restless, prefer activity, minimal nature": {"vata": 2, "pitta": 0, "kapha": 0},
                    "Occasional nature walks, balanced": {"vata": 0, "pitta": 2, "kapha": 0},
                    "Love being in nature, gardening": {"vata": 0, "pitta": 0, "kapha": 2},
                }
            },
        },
        
        "⚕️ UNANI, HOMEOPATHY & SIDDHA INTEGRATION": {
            "Disease Susceptibility": {
                "question": "You are typically susceptible to:",
                "options": {
                    "Nervous disorders, anxiety, insomnia": {"vata": 3, "pitta": 0, "kapha": 0},
                    "Inflammatory conditions, acidity": {"vata": 0, "pitta": 3, "kapha": 0},
                    "Congestion, sluggishness, weight gain": {"vata": 0, "pitta": 0, "kapha": 3},
                }
            },
            "Preference for Treatment": {
                "question": "Your preference for health approach:",
                "options": {
                    "Quick fixes, herbs for specific issues": {"vata": 2, "pitta": 0, "kapha": 0},
                    "Balanced approach with lifestyle changes": {"vata": 0, "pitta": 2, "kapha": 0},
                    "Holistic, preventive, herbal tonics": {"vata": 0, "pitta": 0, "kapha": 2},
                }
            },
        }
    }
    
    return questions

# ============================================================================
# 🧮 DOSHA SCORING ENGINE
# ============================================================================

def calculate_dosha(answers):
    """Rule-based Dosha calculation engine."""
    
    vata_score = 0
    pitta_score = 0
    kapha_score = 0
    
    for category in answers.values():
        for question_key, selected_option in category.items():
            if selected_option:
                questions_data = get_questions()
                
                for category_name, questions_dict in questions_data.items():
                    for q_key, q_data in questions_dict.items():
                        if q_key == question_key:
                            option_scores = q_data["options"].get(selected_option, {})
                            vata_score += option_scores.get("vata", 0)
                            pitta_score += option_scores.get("pitta", 0)
                            kapha_score += option_scores.get("kapha", 0)
    
    total_score = vata_score + pitta_score + kapha_score
    
    if total_score == 0:
        vata_pct = pitta_pct = kapha_pct = 33.33
    else:
        vata_pct = (vata_score / total_score) * 100
        pitta_pct = (pitta_score / total_score) * 100
        kapha_pct = (kapha_score / total_score) * 100
    
    scores = {
        "Vata": vata_pct,
        "Pitta": pitta_pct,
        "Kapha": kapha_pct
    }
    
    sorted_doshas = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    primary_dosha = sorted_doshas[0][0]
    secondary_dosha = sorted_doshas[1][0]
    
    return {
        "vata": vata_pct,
        "pitta": pitta_pct,
        "kapha": kapha_pct,
        "primary": primary_dosha,
        "secondary": secondary_dosha,
        "raw_scores": {
            "vata": vata_score,
            "pitta": pitta_score,
            "kapha": kapha_score
        }
    }

# ============================================================================
# 📋 RECOMMENDATIONS ENGINE
# ============================================================================

def get_recommendations(primary_dosha, secondary_dosha):
    """Generates personalized health recommendations based on Dosha constitution."""
    
    recommendations = {
        "Vata": {
            "color": "#9b59b6",
            "emoji": "🟣",
            "icon": "💨",
            "description": "Vata (Air + Space) - The principle of movement, creativity, and change",
            "characteristics": [
                "🎨 Creative and imaginative",
                "💫 Quick-moving, energetic",
                "🌬️ Changeable and adaptable",
                "🧠 Excellent at multitasking",
                "⚡ Sensitive and intuitive"
            ],
            "imbalance_signs": [
                "🔴 Anxiety and worry",
                "🔴 Insomnia and restlessness",
                "🔴 Dry skin and constipation",
                "🔴 Joint pain and arthritis",
                "🔴 Low energy and fatigue"
            ],
            "diet": [
                "✅ Warm, nourishing, oiled foods",
                "✅ Sweet, salty, sour tastes",
                "✅ Ghee, sesame oil, warm milk",
                "✅ Root vegetables, grains, nuts",
                "✅ Warm herbal teas (ginger, ashwagandha)",
                "❌ Avoid: Raw salads, cold drinks, caffeine excess"
            ],
            "yoga_poses": [
                "🧘 Child's pose (Balasana) - grounding",
                "🧘 Warrior pose (Virabhadrasana) - stability",
                "🧘 Tree pose (Vrksasana) - balance",
                "🧘 Legs up wall (Viparita Karani) - calming",
                "🧘 Supported forward bend - relaxing"
            ],
            "daily_routine": [
                "🕐 Wake at 6 AM, maintain regular schedule",
                "🛁 Warm oil massage (Abhyanga) every morning",
                "🥗 Eat warm, regular meals at same time",
                "🧘 Practice grounding meditation 15 mins",
                "🌙 Sleep by 10 PM, maintain consistent sleep",
                "🎵 Listen to calming music, avoid loud noise"
            ],
            "sleep_advice": [
                "😴 Use heavy blankets and warm clothes",
                "😴 Sleep in a warm room",
                "😴 Drink warm milk with nutmeg before bed",
                "😴 Avoid stimulating activities 1 hour before sleep",
                "😴 Try legs-up-wall pose before sleep"
            ],
            "avoid": [
                "🚫 Excessive caffeine and stimulants",
                "🚫 Staying up late and irregular sleep",
                "🚫 Cold, raw, processed foods",
                "🚫 Excessive travel and constant change",
                "🚫 Stress and worry; practice grounding"
            ],
            "supplements": [
                "🌿 Ashwagandha (stress relief)",
                "🌿 Sesame oil (nourishment)",
                "🌿 Jatamansi (sleep quality)",
                "🌿 Brahmi (mental clarity)"
            ]
        },
        
        "Pitta": {
            "color": "#e74c3c",
            "emoji": "🔴",
            "icon": "🔥",
            "description": "Pitta (Fire + Water) - The principle of transformation, metabolism, and digestion",
            "characteristics": [
                "🔥 Strong metabolism and digestion",
                "💪 Powerful and determined",
                "🧠 Sharp intellect and focus",
                "⚡ Natural leadership abilities",
                "🎯 Goal-oriented and ambitious"
            ],
            "imbalance_signs": [
                "🔴 Acidity and heartburn",
                "🔴 Inflammation and skin issues",
                "🔴 Irritability and anger",
                "🔴 Excessive body heat",
                "🔴 Ulcers and bleeding disorders"
            ],
            "diet": [
                "✅ Cool, wet, heavy foods",
                "✅ Sweet, bitter, astringent tastes",
                "✅ Coconut milk, ghee, cooling oils",
                "✅ Green vegetables, grains, legumes",
                "✅ Cooling herbs (cilantro, mint, fennel)",
                "❌ Avoid: Spicy, fried, hot foods, alcohol, excess salt"
            ],
            "yoga_poses": [
                "🧘 Moon salutation (Chandra Namaskar) - cooling",
                "🧘 Seated forward bend (Paschimottanasana)",
                "🧘 Camel pose (Ustrasana) - opening",
                "🧘 Fish pose (Matsyasana) - cooling",
                "🧘 Bridge pose (Setu Bandhasana)"
            ],
            "daily_routine": [
                "🕐 Wake at 5:30 AM for cool morning walks",
                "🌊 Cool water shower in morning",
                "🥗 Eat cooling foods, don't skip meals",
                "🧘 Practice cooling pranayama (Sitali, Sitkari)",
                "🌙 Keep cool sleeping environment",
                "🎵 Avoid competitive activities; embrace calm"
            ],
            "sleep_advice": [
                "😴 Use cotton, light blankets",
                "😴 Keep bedroom cool and well-ventilated",
                "😴 Drink cool milk with cardamom before bed",
                "😴 Avoid heavy meals 3 hours before sleep",
                "😴 Try cooling breath (Sitali Pranayama)"
            ],
            "avoid": [
                "🚫 Excess spicy, salty, sour foods",
                "🚫 Excess sun exposure and heat",
                "🚫 Alcohol, smoking, intense competition",
                "🚫 Overworking and perfectionism",
                "🚫 Excess oil and fried foods"
            ],
            "supplements": [
                "🌿 Brahmi (cooling, calming)",
                "🌿 Coconut oil (hydrating)",
                "🌿 Aloe vera (anti-inflammatory)",
                "🌿 Triphala (gentle cleansing)"
            ]
        },
        
        "Kapha": {
            "color": "#27ae60",
            "emoji": "🟢",
            "icon": "💧",
            "description": "Kapha (Water + Earth) - The principle of stability, structure, and grounding",
            "characteristics": [
                "💪 Strong, stable, well-built",
                "❤️ Loving, loyal, and compassionate",
                "🧠 Good memory and learning capacity",
                "😌 Calm, patient, and peaceful",
                "🌍 Grounded and reliable"
            ],
            "imbalance_signs": [
                "🔴 Weight gain and sluggishness",
                "🔴 Congestion and sinus issues",
                "🔴 Depression and lethargy",
                "🔴 Excessive sleep and heaviness",
                "🔴 Cloudy mind and procrastination"
            ],
            "diet": [
                "✅ Warm, dry, light foods",
                "✅ Pungent, bitter, astringent tastes",
                "✅ Minimal oil, low-fat dairy",
                "✅ Legumes, green vegetables, spices",
                "✅ Stimulating herbs (ginger, black pepper, turmeric)",
                "❌ Avoid: Heavy, oily, cold, sweet, mucus-forming foods"
            ],
            "yoga_poses": [
                "🧘 Sun salutation (Surya Namaskar) - energizing",
                "🧘 Warrior poses (Virabhadrasana) - strength",
                "🧘 Lion pose (Simhasana) - clearing",
                "🧘 Boat pose (Navasana) - activation",
                "🧘 Twist poses (Parivrtta Trikonasana) - detoxifying"
            ],
            "daily_routine": [
                "🕐 Wake at 5 AM, move before 7 AM",
                "🏃 Vigorous morning exercise or jogging",
                "🌞 Sun exposure, energizing activities",
                "🥗 Eat light, warm, spiced foods",
                "🧘 Practice heating pranayama (Bhastrika)",
                "🌙 Moderate sleep, go to bed by 10 PM"
            ],
            "sleep_advice": [
                "😴 Limit sleep to 6-7 hours maximum",
                "😴 Avoid heavy meals before sleep",
                "😴 Sleep in cooler room (natural cooling)",
                "😴 Avoid daytime napping",
                "😴 Use light blankets"
            ],
            "avoid": [
                "🚫 Excessive rest and daytime sleep",
                "🚫 Heavy, oily, cold foods",
                "🚫 Sedentary lifestyle",
                "🚫 Cold, damp environments",
                "🚫 Isolation and depression; seek activity"
            ],
            "supplements": [
                "🌿 Ginger (digestion, heat)",
                "🌿 Turmeric (anti-inflammatory)",
                "🌿 Guggulu (metabolism support)",
                "🌿 Trikatu (digestive fire)"
            ]
        }
    }
    
    return recommendations

# ============================================================================
# 📊 DASHBOARD & VISUALIZATION
# ============================================================================

def create_dosha_chart(dosha_results):
    """Creates beautiful Plotly visualization of Dosha percentages."""
    
    labels = ["Vata", "Pitta", "Kapha"]
    values = [dosha_results["vata"], dosha_results["pitta"], dosha_results["kapha"]]
    colors = ["#9b59b6", "#e74c3c", "#27ae60"]
    
    fig_pie = go.Figure(data=[go.Pie(
        labels=labels,
        values=values,
        marker=dict(colors=colors, line=dict(color='white', width=3)),
        textposition='inside',
        textinfo='label+percent',
        hovertemplate='<b>%{label}</b><br>Percentage: %{value:.1f}%<extra></extra>'
    )])
    
    fig_pie.update_layout(
        title="🧘 Your Dosha Constitution",
        height=400,
        font=dict(size=12, color="white"),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        showlegend=True
    )
    
    fig_bar = go.Figure(data=[
        go.Bar(
            x=labels,
            y=values,
            marker=dict(color=colors, line=dict(color='white', width=2)),
            text=[f"{v:.1f}%" for v in values],
            textposition='outside',
            hovertemplate='<b>%{x}</b><br>%{y:.1f}%<extra></extra>'
        )
    ])
    
    fig_bar.update_layout(
        title="📊 Dosha Percentage Distribution",
        yaxis_title="Percentage (%)",
        height=400,
        showlegend=False,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color="white", size=12),
        xaxis=dict(showgrid=False),
        yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.2)')
    )
    
    return fig_pie, fig_bar

# ============================================================================
# 🎨 MAIN APPLICATION
# ============================================================================

def main():
    """Main Streamlit application."""
    
    # Apply selected theme
    apply_theme(st.session_state.theme)
    
    # ====================================================================
    # LOGIN PAGE
    # ====================================================================
    
    if not st.session_state.logged_in:
        
        # Add animated medical elements
        st.markdown("""
        <div class="medical-element medical-1" style="left: 5%; top: 10%;">💊</div>
        <div class="medical-element medical-2" style="left: 10%; top: 30%;">🩺</div>
        <div class="medical-element medical-3" style="left: 15%; top: 60%;">❤️</div>
        <div class="medical-element medical-4" style="left: 80%; top: 15%;">💉</div>
        <div class="medical-element medical-5" style="left: 85%; top: 50%;">🏥</div>
        <div class="medical-element medical-6" style="left: 90%; top: 70%;">⚕️</div>
        <div class="medical-element medical-7" style="left: 20%; top: 80%;">🧬</div>
        <div class="medical-element medical-8" style="left: 75%; top: 25%;">💉</div>
        """, unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns([1, 2, 1])
        
        with col2:
            st.markdown("""
            <div style="text-align: center; padding: 40px 20px; animation: slideInDown 0.6s ease-out;">
                <h1 style="color: white; font-size: 2.5em; margin-bottom: 10px; text-shadow: 0 4px 8px rgba(0,0,0,0.4);">🌿 DOSHA PROFILING 🌿</h1>
                <p style="font-size: 18px; color: rgba(255,255,255,0.9); opacity: 0.9;">Personalized Holistic Health Recommendations</p>
            </div>
            """, unsafe_allow_html=True)
            
            # Theme selector
            st.markdown("""
            <div style="margin: 20px 0; text-align: center;">
                <h3 style="color: white; margin-bottom: 10px;">🎨 Choose Your Theme</h3>
            </div>
            """, unsafe_allow_html=True)
            theme_names = [v["name"] for v in THEMES.values()]
            selected_theme = st.selectbox(
                "Select theme:",
                list(THEMES.keys()),
                format_func=lambda x: THEMES[x]["name"],
                key="theme_selector",
                label_visibility="collapsed"
            )
            st.session_state.theme = selected_theme
            
            # Auth tabs with enhanced styling
            auth_tab1, auth_tab2 = st.tabs(["🔐 Login", "📝 Register"])
            
            with auth_tab1:
                st.markdown("""
                <div style="background: rgba(255,255,255,0.05); padding: 20px; border-radius: 15px; border: 2px solid rgba(102,126,234,0.3); backdrop-filter: blur(10px); margin-bottom: 20px;">
                    <h3 style="color: white; text-align: center; margin-top: 0;">Welcome Back! 👋</h3>
                    <p style="color: rgba(255,255,255,0.8); text-align: center; font-size: 14px;">Enter your credentials to access your profile</p>
                </div>
                """, unsafe_allow_html=True)
                
                # Simple login inputs with enhanced styling
                login_email = st.text_input(
                    "📧 Email",
                    key="login_email_simple",
                    placeholder="demo@dosha.com",
                    help="Enter your registered email"
                )
                login_password = st.text_input(
                    "🔑 Password",
                    type="password",
                    key="login_password_simple",
                    placeholder="Enter your password",
                    help="Enter your password"
                )
                
                # Login button with enhanced styling
                st.markdown("<div style='margin-top: 20px;'></div>", unsafe_allow_html=True)
                col_login1, col_login2, col_login3 = st.columns([1, 1, 1])
                with col_login1:
                    if st.button(
                        "🔓 Login",
                        use_container_width=True,
                        key="login_btn_submit"
                    ):
                        if login_email and login_password:
                            success, message = auth_system.authenticate(login_email, login_password)
                            if success:
                                st.session_state.logged_in = True
                                st.session_state.user_email = login_email
                                st.session_state.user_name = message
                                st.success(f"✨ Welcome, {message}! 🎉")
                                st.balloons()
                                import time
                                time.sleep(1.5)
                                st.rerun()
                            else:
                                st.error(f"❌ {message}")
                        else:
                            st.warning("⚠️ Please enter both email and password")
                
                st.markdown("""
                <div style="margin-top: 20px; padding: 15px; background: rgba(102,126,234,0.15); border-radius: 12px; border-left: 4px solid #667eea;">
                    <p style="color: rgba(255,255,255,0.9); margin: 0; font-weight: 500;">📋 Demo Credentials</p>
                    <p style="color: rgba(255,255,255,0.8); margin: 5px 0 0 0; font-size: 13px;"><strong>Email:</strong> demo@dosha.com</p>
                    <p style="color: rgba(255,255,255,0.8); margin: 3px 0 0 0; font-size: 13px;"><strong>Password:</strong> demo123</p>
                </div>
                """, unsafe_allow_html=True)
            
            with auth_tab2:
                st.markdown("""
                <div style="background: rgba(255,255,255,0.05); padding: 20px; border-radius: 15px; border: 2px solid rgba(102,126,234,0.3); backdrop-filter: blur(10px); margin-bottom: 20px;">
                    <h3 style="color: white; text-align: center; margin-top: 0;">Join Our Community 🎉</h3>
                    <p style="color: rgba(255,255,255,0.8); text-align: center; font-size: 14px;">Create an account to start your personalized health journey</p>
                </div>
                """, unsafe_allow_html=True)
                
                # Simple registration inputs (without form)
                reg_name = st.text_input(
                    "👤 Full Name",
                    key="reg_name_simple",
                    placeholder="Your Full Name",
                    help="Enter your full name"
                )
                reg_email = st.text_input(
                    "📧 Email",
                    key="reg_email_simple",
                    placeholder="your@email.com",
                    help="Enter your email address"
                )
                reg_password = st.text_input(
                    "🔑 Password",
                    type="password",
                    key="reg_password_simple",
                    placeholder="Create a secure password",
                    help="Create a strong password"
                )
                reg_password_confirm = st.text_input(
                    "🔑 Confirm Password",
                    type="password",
                    key="reg_confirm_simple",
                    placeholder="Re-enter your password",
                    help="Confirm your password"
                )
                
                # Register button
                st.markdown("<div style='margin-top: 20px;'></div>", unsafe_allow_html=True)
                col_reg1, col_reg2, col_reg3 = st.columns([1, 1, 1])
                with col_reg1:
                    if st.button(
                        "📝 Register",
                        use_container_width=True,
                        key="register_btn_submit"
                    ):
                        if not all([reg_name, reg_email, reg_password, reg_password_confirm]):
                            st.warning("⚠️ Please fill all fields")
                        elif reg_password != reg_password_confirm:
                            st.error("❌ Passwords don't match")
                        elif len(reg_password) < 6:
                            st.error("❌ Password must be at least 6 characters")
                        else:
                            success, message = auth_system.register_user(reg_email, reg_password, reg_name)
                            if success:
                                st.success(f"✨ {message} Now login to continue!")
                                st.balloons()
                                import time
                                time.sleep(1)
                            else:
                                st.error(f"❌ {message}")
    
    # ====================================================================
    # MAIN APPLICATION (After Login)
    # ====================================================================
    
    else:
        # Sidebar with user info and logout
        with st.sidebar:
            st.markdown("---")
            st.markdown(f"### 👤 {st.session_state.user_name}")
            st.markdown(f"📧 {st.session_state.user_email}")
            
            # Theme selector in sidebar
            st.markdown("### 🎨 Theme")
            new_theme = st.selectbox(
                "Select theme:",
                list(THEMES.keys()),
                index=list(THEMES.keys()).index(st.session_state.theme),
                format_func=lambda x: THEMES[x]["name"],
                key="sidebar_theme"
            )
            if new_theme != st.session_state.theme:
                st.session_state.theme = new_theme
                st.rerun()
            
            st.markdown("---")
            if st.button("🔒 Logout", use_container_width=True):
                st.session_state.logged_in = False
                st.session_state.user_email = None
                st.session_state.user_name = None
                st.session_state.answers = {}
                st.session_state.submitted = False
                st.rerun()
        
        # Header
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.markdown("""
            <div style="text-align: center;">
                <h1>🌿 DOSHA PROFILING SYSTEM 🌿</h1>
                <h3>Welcome, {name}!</h3>
            </div>
            """.format(name=st.session_state.user_name), unsafe_allow_html=True)
        
        # Intro disclaimer
        with st.expander("ℹ️ How This Works & Important Disclaimer"):
            st.markdown("""
            ### 🎯 What is Dosha Profiling?
            
            According to Ayurvedic medicine, **Dosha** refers to three fundamental energies:
            
            - **🟣 Vata** (Air + Space): Governs movement, circulation, and communication
            - **🔴 Pitta** (Fire + Water): Governs metabolism, digestion, and transformation
            - **🟢 Kapha** (Water + Earth): Governs structure, stability, and nourishment
            
            ### ⚠️ DISCLAIMER
            
            This tool is **NOT** a medical diagnosis tool. It provides educational information only.
            **Always consult qualified healthcare professionals before making health decisions.**
            """)
        
        # Questionnaire
        if not st.session_state.submitted:
            st.markdown("---")
            st.markdown("""
            <div style="animation: slideInDown 0.6s ease-out;">
                <h3 style="color: white; text-align: center; margin-bottom: 10px;">📋 Dosha Questionnaire</h3>
                <p style="text-align: center; color: rgba(255,255,255,0.8); font-style: italic;">Your honest answers help us accurately determine your Dosha constitution</p>
                <div class="section-divider"></div>
            </div>
            """, unsafe_allow_html=True)
            
            questions_data = get_questions()
            total_questions = sum(len(q_dict) for q_dict in questions_data.values())
            answered_questions = sum(len(v) for v in st.session_state.answers.values())
            progress = answered_questions / total_questions if total_questions > 0 else 0
            
            # Progress bar
            st.markdown(f"""
            <div style="margin: 20px 0; animation: slideInUp 0.5s ease-out;">
                <div style="display: flex; justify-content: space-between; margin-bottom: 8px;">
                    <span style="color: white; font-weight: bold;">Progress: {answered_questions}/{total_questions}</span>
                    <span style="color: rgba(255,255,255,0.7);">{int(progress*100)}%</span>
                </div>
                <div style="width: 100%; height: 6px; background: rgba(255,255,255,0.1); border-radius: 3px; overflow: hidden;">
                    <div style="width: {progress*100}%; height: 100%; background: linear-gradient(90deg, #667eea 0%, #764ba2 100%); border-radius: 3px; transition: width 0.5s ease; box-shadow: 0 0 10px rgba(102,126,234,0.6);"></div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            question_counter = 0
            for category_name, questions_dict in questions_data.items():
                st.markdown(f"""
                <div style="margin-top: 30px; animation: slideInUp 0.6s ease-out;">
                    <h4 style="color: #667eea; border-left: 4px solid #667eea; padding-left: 15px;">{category_name}</h4>
                </div>
                """, unsafe_allow_html=True)
                
                if category_name not in st.session_state.answers:
                    st.session_state.answers[category_name] = {}
                
                for question_key, question_data in questions_dict.items():
                    question_counter += 1
                    st.markdown(f"""
                    <div class="question-card" style="padding: 15px; margin: 15px 0; background: rgba(102,126,234,0.1); border-radius: 10px; animation-delay: {question_counter*0.05}s;">
                        <span style="color: #667eea; font-weight: bold; margin-right: 10px;">Q{question_counter}.</span>
                        <span style="color: white; font-weight: 500;">{question_data['question']}</span>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    options = list(question_data["options"].keys())
                    
                    selected = st.radio(
                        label="Choose one:",
                        options=options,
                        key=f"radio_{category_name}_{question_key}",
                        horizontal=False
                    )
                    
                    st.session_state.answers[category_name][question_key] = selected
                    st.markdown("")
            
            col1, col2, col3 = st.columns([1, 1, 1])
            with col2:
                if st.button("✨ Calculate My Dosha Profile", use_container_width=True, key="submit_btn"):
                    questions_data = get_questions()
                    total_questions = sum(len(q_dict) for q_dict in questions_data.values())
                    answered_questions = sum(len(v) for v in st.session_state.answers.values())
                    
                    if answered_questions == total_questions:
                        st.session_state.submitted = True
                        st.session_state.show_recommendations = True
                        st.rerun()
                    else:
                        st.error(f"⚠️ Please answer all questions! ({answered_questions}/{total_questions} answered)")
        
        # Results
        if st.session_state.submitted and st.session_state.show_recommendations:
            
            dosha_results = calculate_dosha(st.session_state.answers)
            recommendations_data = get_recommendations(dosha_results["primary"], dosha_results["secondary"])
            
            # Success animation with celebration
            st.markdown("""
            <div style="text-align: center; animation: slideInDown 0.8s ease-out;">
                <h2 style="color: #667eea; font-size: 2.5em; margin-bottom: 10px;">✨ Analysis Complete! ✨</h2>
                <p style="color: rgba(255,255,255,0.8); font-size: 1.1em;">Here are your personalized Dosha results</p>
                <div class="section-divider"></div>
            </div>
            """, unsafe_allow_html=True)
            
            # Main cards with advanced animations
            col1, col2 = st.columns(2)
            
            with col1:
                primary_color = recommendations_data[dosha_results["primary"]]["color"]
                st.markdown(f"""
                <div class="result-card" style="
                    background: linear-gradient(135deg, {primary_color} 0%, {primary_color}dd 100%);
                    padding: 30px;
                    border-radius: 15px;
                    color: white;
                    text-align: center;
                    box-shadow: 0 15px 40px rgba(0,0,0,0.3);
                    border: 2px solid rgba(255,255,255,0.2);
                    backdrop-filter: blur(10px);
                    transition: all 0.3s ease;
                    animation: slideInLeft 0.6s cubic-bezier(0.34, 1.56, 0.64, 1);
                ">
                    <div style="animation: float 3s ease-in-out infinite;">
                        <h2 style="font-size: 1.2em; margin: 0; opacity: 0.9;">🟣 PRIMARY DOSHA</h2>
                        <h1 style="font-size: 3.5em; margin: 15px 0; text-shadow: 0 4px 8px rgba(0,0,0,0.3);">{dosha_results['primary']}</h1>
                        <div style="background: rgba(255,255,255,0.1); padding: 15px; border-radius: 10px; backdrop-filter: blur(5px);">
                            <h3 style="margin: 0; font-size: 1.8em;">{dosha_results['vata' if dosha_results['primary'].lower() == 'vata' else 'pitta' if dosha_results['primary'].lower() == 'pitta' else 'kapha']:.1f}%</h3>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                secondary_color = recommendations_data[dosha_results["secondary"]]["color"]
                st.markdown(f"""
                <div class="result-card" style="
                    background: linear-gradient(135deg, {secondary_color} 0%, {secondary_color}dd 100%);
                    padding: 30px;
                    border-radius: 15px;
                    color: white;
                    text-align: center;
                    box-shadow: 0 15px 40px rgba(0,0,0,0.3);
                    border: 2px solid rgba(255,255,255,0.2);
                    backdrop-filter: blur(10px);
                    transition: all 0.3s ease;
                    animation: slideInRight 0.6s cubic-bezier(0.34, 1.56, 0.64, 1);
                ">
                    <div style="animation: float 3s ease-in-out infinite; animation-delay: 0.5s;">
                        <h2 style="font-size: 1.2em; margin: 0; opacity: 0.9;">🔴 SECONDARY DOSHA</h2>
                        <h1 style="font-size: 3.5em; margin: 15px 0; text-shadow: 0 4px 8px rgba(0,0,0,0.3);">{dosha_results['secondary']}</h1>
                        <div style="background: rgba(255,255,255,0.1); padding: 15px; border-radius: 10px; backdrop-filter: blur(5px);">
                            <h3 style="margin: 0; font-size: 1.8em;">{dosha_results['kapha' if dosha_results['secondary'].lower() == 'kapha' else 'pitta' if dosha_results['secondary'].lower() == 'pitta' else 'vata']:.1f}%</h3>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            
            # Visualizations
            st.markdown("""
            <div style="margin-top: 30px; animation: slideInUp 0.6s ease-out;">
                <h3 style="color: white; border-left: 4px solid #667eea; padding-left: 15px;">📊 Your Dosha Distribution</h3>
            </div>
            """, unsafe_allow_html=True)
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("""
                <div style="animation: slideInLeft 0.7s ease-out;">
                """, unsafe_allow_html=True)
                fig_pie, _ = create_dosha_chart(dosha_results)
                st.plotly_chart(fig_pie, use_container_width=True)
                st.markdown("</div>", unsafe_allow_html=True)
            
            with col2:
                st.markdown("""
                <div style="animation: slideInRight 0.7s ease-out;">
                """, unsafe_allow_html=True)
                _, fig_bar = create_dosha_chart(dosha_results)
                st.plotly_chart(fig_bar, use_container_width=True)
                st.markdown("</div>", unsafe_allow_html=True)
            
            # Recommendations tabs
            st.markdown("""
            <div style="margin-top: 30px; animation: slideInUp 0.6s ease-out;">
                <div class="section-divider"></div>
                <h2 style="color: white; text-align: center; margin: 30px 0;">🌿 Personalized Recommendations</h2>
            </div>
            """, unsafe_allow_html=True)
            
            primary_rec = recommendations_data[dosha_results["primary"]]
            
            tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
                "🥗 Diet",
                "🧘 Yoga",
                "📅 Daily Routine",
                "😴 Sleep",
                "🚫 Avoid",
                "💊 Supplements"
            ])
            
            with tab1:
                st.markdown("""
                <div style="animation: fadeIn 0.5s ease-out;">
                    <h3 style="color: #667eea; border-left: 4px solid #667eea; padding-left: 15px;">🥗 Dietary Recommendations</h3>
                </div>
                """, unsafe_allow_html=True)
                for idx, rec in enumerate(primary_rec["diet"]):
                    st.markdown(f"""
                    <div style="animation: slideInLeft 0.5s ease-out; animation-delay: {idx*0.1}s; padding: 10px; margin: 8px 0; background: rgba(102,126,234,0.1); border-radius: 8px; border-left: 3px solid #667eea;">
                        {rec}
                    </div>
                    """, unsafe_allow_html=True)
            
            with tab2:
                st.markdown("""
                <div style="animation: fadeIn 0.5s ease-out;">
                    <h3 style="color: #667eea; border-left: 4px solid #667eea; padding-left: 15px;">🧘 Recommended Yoga Poses</h3>
                </div>
                """, unsafe_allow_html=True)
                for idx, pose in enumerate(primary_rec["yoga_poses"]):
                    st.markdown(f"""
                    <div style="animation: slideInLeft 0.5s ease-out; animation-delay: {idx*0.1}s; padding: 10px; margin: 8px 0; background: rgba(102,126,234,0.1); border-radius: 8px; border-left: 3px solid #667eea;">
                        {pose}
                    </div>
                    """, unsafe_allow_html=True)
            
            with tab3:
                st.markdown("""
                <div style="animation: fadeIn 0.5s ease-out;">
                    <h3 style="color: #667eea; border-left: 4px solid #667eea; padding-left: 15px;">📅 Daily Routine Tips</h3>
                </div>
                """, unsafe_allow_html=True)
                for idx, tip in enumerate(primary_rec["daily_routine"]):
                    st.markdown(f"""
                    <div style="animation: slideInLeft 0.5s ease-out; animation-delay: {idx*0.1}s; padding: 10px; margin: 8px 0; background: rgba(102,126,234,0.1); border-radius: 8px; border-left: 3px solid #667eea;">
                        {tip}
                    </div>
                    """, unsafe_allow_html=True)
            
            with tab4:
                st.markdown("""
                <div style="animation: fadeIn 0.5s ease-out;">
                    <h3 style="color: #667eea; border-left: 4px solid #667eea; padding-left: 15px;">😴 Sleep & Rest Advice</h3>
                </div>
                """, unsafe_allow_html=True)
                for idx, tip in enumerate(primary_rec["sleep_advice"]):
                    st.markdown(f"""
                    <div style="animation: slideInLeft 0.5s ease-out; animation-delay: {idx*0.1}s; padding: 10px; margin: 8px 0; background: rgba(102,126,234,0.1); border-radius: 8px; border-left: 3px solid #667eea;">
                        {tip}
                    </div>
                    """, unsafe_allow_html=True)
            
            with tab5:
                st.markdown("""
                <div style="animation: fadeIn 0.5s ease-out;">
                    <h3 style="color: #667eea; border-left: 4px solid #667eea; padding-left: 15px;">🚫 Habits to Avoid</h3>
                </div>
                """, unsafe_allow_html=True)
                for idx, habit in enumerate(primary_rec["avoid"]):
                    st.markdown(f"""
                    <div style="animation: slideInLeft 0.5s ease-out; animation-delay: {idx*0.1}s; padding: 10px; margin: 8px 0; background: rgba(231,76,60,0.1); border-radius: 8px; border-left: 3px solid #e74c3c;">
                        {habit}
                    </div>
                    """, unsafe_allow_html=True)
            
            with tab6:
                st.markdown("""
                <div style="animation: fadeIn 0.5s ease-out;">
                    <h3 style="color: #667eea; border-left: 4px solid #667eea; padding-left: 15px;">💊 Recommended Supplements</h3>
                    <p style="color: rgba(255,255,255,0.7); font-style: italic; margin-bottom: 20px;">Consult an Ayurvedic practitioner before starting supplements</p>
                </div>
                """, unsafe_allow_html=True)
                for idx, supp in enumerate(primary_rec["supplements"]):
                    st.markdown(f"""
                    <div style="animation: slideInLeft 0.5s ease-out; animation-delay: {idx*0.1}s; padding: 10px; margin: 8px 0; background: rgba(102,126,234,0.1); border-radius: 8px; border-left: 3px solid #667eea;">
                        {supp}
                    </div>
                    """, unsafe_allow_html=True)
            
            # Action buttons
            st.markdown("""
            <div style="margin-top: 40px; animation: slideInUp 0.6s ease-out;">
                <div class="section-divider"></div>
            </div>
            """, unsafe_allow_html=True)
            st.markdown("""
            <h2 style="color: white; text-align: center; margin: 30px 0;">📥 📤 Download & Share Your Results</h2>
            """, unsafe_allow_html=True)
            
            col1, col2, col3, col4 = st.columns(4)
            
            # Download PDF
            with col1:
                if st.button("📥 Download PDF Report", use_container_width=True, key="pdf_btn"):
                    pdf_buffer = generate_pdf_report(
                        st.session_state.user_name,
                        dosha_results,
                        recommendations_data
                    )
                    if pdf_buffer:
                        st.download_button(
                            label="📥 Download PDF",
                            data=pdf_buffer,
                            file_name=f"Dosha_Report_{st.session_state.user_name}_{datetime.now().strftime('%Y%m%d')}.pdf",
                            mime="application/pdf",
                            use_container_width=True
                        )
            
            # Share text
            with col2:
                if st.button("📤 Share Results", use_container_width=True, key="share_btn"):
                    share_text = generate_share_text(
                        dosha_results['primary'],
                        dosha_results['secondary'],
                        dosha_results['vata'],
                        dosha_results['pitta'],
                        dosha_results['kapha']
                    )
                    st.markdown("### Share Your Results")
                    st.text_area("Copy this text to share:", share_text, height=150)
            
            # Retake
            with col4:
                if st.button("🔄 Retake Quiz", use_container_width=True, key="retake_btn"):
                    st.session_state.submitted = False
                    st.session_state.show_recommendations = False
                    st.session_state.answers = {}
                    st.rerun()
            
            # Summary report
            st.markdown("---")
            with st.expander("📄 Detailed Report Summary"):
                st.markdown(f"""
                ### Your Dosha Profile Report
                **Generated**: {datetime.now().strftime("%B %d, %Y at %I:%M %p")}
                **User**: {st.session_state.user_name}
                
                #### Constitution Analysis
                - **Primary Dosha**: {dosha_results['primary']} ({dosha_results['vata' if dosha_results['primary'].lower() == 'vata' else 'pitta' if dosha_results['primary'].lower() == 'pitta' else 'kapha']:.1f}%)
                - **Secondary Dosha**: {dosha_results['secondary']} ({dosha_results['kapha' if dosha_results['secondary'].lower() == 'kapha' else 'pitta' if dosha_results['secondary'].lower() == 'pitta' else 'vata']:.1f}%)
                
                #### Key Recommendations
                1. Focus on {dosha_results['primary'].lower()}-balancing practices
                2. Incorporate secondary dosha ({dosha_results['secondary'].lower()}) awareness
                3. Maintain consistency in daily routine
                4. Monitor for early warning signs
                5. Consult practitioner quarterly
                """)
        
        # Footer
        st.markdown("---")
        col1, col2, col3 = st.columns([1, 1, 1])
        with col2:
            st.markdown("""
            <div style="text-align: center; color: #999; font-size: 12px;">
                <p>🌿 Built with ❤️ for Holistic Wellness</p>
                <p>Dosha Profiling System v2.0 | Enhanced Edition</p>
                <p><b>⚠️ DISCLAIMER:</b> This tool is NOT a medical diagnosis tool.</p>
                <p>Always consult qualified healthcare professionals.</p>
            </div>
            """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
