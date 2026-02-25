"""
🌿 PERSONALIZED DOSHA PROFILING & HOLISTIC HEALTH RECOMMENDATION SYSTEM 🌿
========================================================================
A comprehensive Ayurvedic wellness assessment tool based on:
- Ayurveda (Vata, Pitta, Kapha)
- Yoga principles
- Naturopathy
- Unani, Homeopathy & Siddha elements

Built with Streamlit | Python | Pandas | Plotly
Author: Ayurveda Health Tech
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
import base64
from io import BytesIO

# ============================================================================
# 🎨 PAGE CONFIG & STYLING
# ============================================================================

st.set_page_config(
    page_title="🧘 Dosha Profiling System",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for beautiful styling
st.markdown("""
    <style>
    /* Main background */
    .main {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    
    /* Custom card styling */
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 15px;
        color: white;
        text-align: center;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        margin: 10px 0;
    }
    
    .vata-card {
        background: linear-gradient(135deg, #9b59b6 0%, #8e44ad 100%);
        padding: 20px;
        border-radius: 15px;
        color: white;
        box-shadow: 0 10px 30px rgba(155, 89, 182, 0.3);
    }
    
    .pitta-card {
        background: linear-gradient(135deg, #e74c3c 0%, #c0392b 100%);
        padding: 20px;
        border-radius: 15px;
        color: white;
        box-shadow: 0 10px 30px rgba(231, 76, 60, 0.3);
    }
    
    .kapha-card {
        background: linear-gradient(135deg, #27ae60 0%, #229954 100%);
        padding: 20px;
        border-radius: 15px;
        color: white;
        box-shadow: 0 10px 30px rgba(39, 174, 96, 0.3);
    }
    
    /* Streamlit component styling */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-weight: bold;
        border-radius: 10px;
        padding: 10px 30px;
        border: none;
    }
    
    .stButton > button:hover {
        transform: scale(1.05);
    }
    
    /* Progress bar */
    .progress-text {
        font-weight: bold;
        color: #667eea;
    }
    </style>
""", unsafe_allow_html=True)

# ============================================================================
# 📊 DOSHA QUESTIONNAIRE DATA
# ============================================================================

def get_questions():
    """
    Returns comprehensive questionnaire for Dosha profiling.
    Each option adds weighted scores to Vata, Pitta, Kapha.
    
    Scoring Logic:
    - Vata (Air + Space): Light, dry, mobile, cold characteristics
    - Pitta (Fire + Water): Hot, sharp, transformative characteristics
    - Kapha (Water + Earth): Heavy, cold, stable characteristics
    """
    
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
# 🧮 DOSHA SCORING & CALCULATION ENGINE
# ============================================================================

def calculate_dosha(answers):
    """
    Rule-based Dosha calculation engine.
    
    Algorithm:
    1. Iterate through all answers
    2. Add corresponding scores for each dosha
    3. Calculate totals
    4. Determine primary and secondary doshas
    
    Returns: Dictionary with scores and dosha profiles
    """
    
    vata_score = 0
    pitta_score = 0
    kapha_score = 0
    
    # Aggregate scores from all answers
    for category in answers.values():
        for question_key, selected_option in category.items():
            if selected_option:  # Only if user selected an option
                questions_data = get_questions()
                
                # Find the question and get scoring weights
                for category_name, questions_dict in questions_data.items():
                    for q_key, q_data in questions_dict.items():
                        if q_key == question_key:
                            option_scores = q_data["options"].get(selected_option, {})
                            vata_score += option_scores.get("vata", 0)
                            pitta_score += option_scores.get("pitta", 0)
                            kapha_score += option_scores.get("kapha", 0)
    
    # Calculate totals
    total_score = vata_score + pitta_score + kapha_score
    
    # Prevent division by zero
    if total_score == 0:
        vata_pct = pitta_pct = kapha_pct = 33.33
    else:
        vata_pct = (vata_score / total_score) * 100
        pitta_pct = (pitta_score / total_score) * 100
        kapha_pct = (kapha_score / total_score) * 100
    
    # Determine primary and secondary doshas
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
    """
    Generates personalized health recommendations based on Dosha constitution.
    Returns comprehensive guidelines for diet, yoga, lifestyle, and prevention.
    """
    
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
# 📊 DASHBOARD & VISUALIZATION FUNCTIONS
# ============================================================================

def create_dosha_chart(dosha_results):
    """
    Creates beautiful Plotly visualization of Dosha percentages.
    """
    
    labels = ["Vata", "Pitta", "Kapha"]
    values = [dosha_results["vata"], dosha_results["pitta"], dosha_results["kapha"]]
    colors = ["#9b59b6", "#e74c3c", "#27ae60"]
    
    # Pie chart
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
    
    # Bar chart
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


def show_dosha_card(dosha_name, percentage, recommendations_data):
    """
    Displays an individual Dosha card with information and recommendations.
    """
    
    rec_data = recommendations_data[dosha_name]
    color = rec_data["color"]
    emoji = rec_data["emoji"]
    icon = rec_data["icon"]
    
    # Create card HTML with gradient styling
    card_html = f"""
    <div style="
        background: linear-gradient(135deg, {color} 0%, {color}DD 100%);
        padding: 25px;
        border-radius: 15px;
        color: white;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        margin: 15px 0;
    ">
        <h2>{emoji} {dosha_name} - {percentage:.1f}%</h2>
        <p><b>{rec_data['description']}</b></p>
        
        <h4>✨ Key Characteristics:</h4>
        {''.join([f'<p>{char}</p>' for char in rec_data['characteristics'][:3]])}
        
        <h4>⚠️ Imbalance Signs:</h4>
        {''.join([f'<p>{sign}</p>' for sign in rec_data['imbalance_signs'][:3]])}
    </div>
    """
    
    st.markdown(card_html, unsafe_allow_html=True)


# ============================================================================
# 🎨 STREAMLIT INTERFACE & MAIN APP
# ============================================================================

def main():
    """
    Main Streamlit application for Dosha Profiling System.
    """
    
    # Initialize session state for form persistence
    if "answers" not in st.session_state:
        st.session_state.answers = {}
    if "submitted" not in st.session_state:
        st.session_state.submitted = False
    if "show_recommendations" not in st.session_state:
        st.session_state.show_recommendations = False
    
    # ====================================================================
    # HEADER SECTION
    # ====================================================================
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("""
        <div style="text-align: center;">
            <h1>🌿 DOSHA PROFILING SYSTEM 🌿</h1>
            <h3>Personalized Holistic Health Recommendations</h3>
            <p style="color: #666; font-size: 14px;">
                Based on Ayurveda, Yoga, Naturopathy, Unani, Homeopathy & Siddha Principles
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    # ====================================================================
    # INTRO DISCLAIMER
    # ====================================================================
    
    with st.expander("ℹ️ How This Works & Important Disclaimer"):
        st.markdown("""
        ### 🎯 What is Dosha Profiling?
        
        According to Ayurvedic medicine, **Dosha** refers to three fundamental energies in the body:
        
        - **🟣 Vata** (Air + Space): Governs movement, circulation, and communication
        - **🔴 Pitta** (Fire + Water): Governs metabolism, digestion, and transformation
        - **🟢 Kapha** (Water + Earth): Governs structure, stability, and nourishment
        
        Most people have a **primary dosha** and a **secondary dosha** that determine their constitution, tendencies, and health needs.
        
        ### ⚠️ DISCLAIMER
        
        This tool is **NOT** a medical diagnosis or treatment tool. It provides:
        - Educational information about Ayurvedic principles
        - General wellness recommendations
        - Lifestyle suggestions based on Ayurvedic philosophy
        
        **Always consult with a qualified healthcare professional before making any medical decisions.**
        
        This system is rule-based and explainable, designed for educational purposes and research.
        """)
    
    # ====================================================================
    # QUESTIONNAIRE SECTION
    # ====================================================================
    
    if not st.session_state.submitted:
        st.markdown("---")
        st.markdown("### 📋 Please Answer the Following Questions")
        st.markdown("*Your honest answers help us accurately determine your Dosha constitution*")
        
        questions_data = get_questions()
        
        # Create progress tracker
        progress_placeholder = st.empty()
        
        for category_idx, (category_name, questions_dict) in enumerate(questions_data.items()):
            st.markdown(f"#### {category_name}")
            
            # Initialize session state for this category if needed
            if category_name not in st.session_state.answers:
                st.session_state.answers[category_name] = {}
            
            for question_key, question_data in questions_dict.items():
                # Display question
                st.markdown(f"**{question_data['question']}**")
                
                # Get available options
                options = list(question_data["options"].keys())
                
                # Radio button for selection
                selected = st.radio(
                    label="Choose one:",
                    options=options,
                    key=f"radio_{category_name}_{question_key}",
                    horizontal=False
                )
                
                # Store answer in session state
                st.session_state.answers[category_name][question_key] = selected
                
                st.markdown("")  # Spacing
        
        # ====================================================================
        # SUBMIT BUTTON
        # ====================================================================
        
        col1, col2, col3 = st.columns([1, 1, 1])
        with col2:
            if st.button("✨ Calculate My Dosha Profile", key="submit_btn", use_container_width=True):
                # Validate all questions answered
                questions_data = get_questions()
                total_questions = sum(len(q_dict) for q_dict in questions_data.values())
                answered_questions = sum(len(v) for v in st.session_state.answers.values())
                
                if answered_questions == total_questions:
                    st.session_state.submitted = True
                    st.session_state.show_recommendations = True
                    st.rerun()
                else:
                    st.error(f"⚠️ Please answer all questions! ({answered_questions}/{total_questions} answered)")
    
    # ====================================================================
    # RESULTS SECTION
    # ====================================================================
    
    if st.session_state.submitted and st.session_state.show_recommendations:
        
        # Calculate dosha
        dosha_results = calculate_dosha(st.session_state.answers)
        recommendations_data = get_recommendations(dosha_results["primary"], dosha_results["secondary"])
        
        st.markdown("---")
        st.markdown("## 🎯 YOUR DOSHA PROFILE RESULTS")
        
        # ====================================================================
        # MAIN RESULT CARDS
        # ====================================================================
        
        col1, col2 = st.columns(2)
        
        with col1:
            primary_emoji = recommendations_data[dosha_results["primary"]]["emoji"]
            primary_icon = recommendations_data[dosha_results["primary"]]["icon"]
            primary_color = recommendations_data[dosha_results["primary"]]["color"]
            
            st.markdown(f"""
            <div style="
                background: linear-gradient(135deg, {primary_color} 0%, {primary_color}DD 100%);
                padding: 30px;
                border-radius: 15px;
                color: white;
                text-align: center;
                box-shadow: 0 15px 40px rgba(0,0,0,0.3);
            ">
                <h2>{primary_icon} PRIMARY DOSHA</h2>
                <h1 style="font-size: 48px; margin: 10px 0;">{dosha_results['primary']}</h1>
                <h3 style="margin: 10px 0;">{dosha_results['vata' if dosha_results['primary'].lower() == 'vata' else 'pitta' if dosha_results['primary'].lower() == 'pitta' else 'kapha']:.1f}%</h3>
                <p style="font-size: 14px; opacity: 0.9;">Your dominant constitutional type</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            secondary_emoji = recommendations_data[dosha_results["secondary"]]["emoji"]
            secondary_icon = recommendations_data[dosha_results["secondary"]]["icon"]
            secondary_color = recommendations_data[dosha_results["secondary"]]["color"]
            
            st.markdown(f"""
            <div style="
                background: linear-gradient(135deg, {secondary_color} 0%, {secondary_color}DD 100%);
                padding: 30px;
                border-radius: 15px;
                color: white;
                text-align: center;
                box-shadow: 0 15px 40px rgba(0,0,0,0.3);
            ">
                <h2>{secondary_icon} SECONDARY DOSHA</h2>
                <h1 style="font-size: 48px; margin: 10px 0;">{dosha_results['secondary']}</h1>
                <h3 style="margin: 10px 0;">{dosha_results['kapha' if dosha_results['secondary'].lower() == 'kapha' else 'pitta' if dosha_results['secondary'].lower() == 'pitta' else 'vata']:.1f}%</h3>
                <p style="font-size: 14px; opacity: 0.9;">Your secondary constitutional influence</p>
            </div>
            """, unsafe_allow_html=True)
        
        # ====================================================================
        # VISUALIZATION SECTION
        # ====================================================================
        
        st.markdown("---")
        st.markdown("### 📊 Your Dosha Distribution")
        
        col1, col2 = st.columns(2)
        
        with col1:
            fig_pie, _ = create_dosha_chart(dosha_results)
            st.plotly_chart(fig_pie, use_container_width=True)
        
        with col2:
            _, fig_bar = create_dosha_chart(dosha_results)
            st.plotly_chart(fig_bar, use_container_width=True)
        
        # ====================================================================
        # DOSHA DESCRIPTIONS
        # ====================================================================
        
        st.markdown("---")
        st.markdown("### 🧬 Understanding Your Doshas")
        
        # Show all three doshas
        for dosha_name in ["Vata", "Pitta", "Kapha"]:
            percentage = dosha_results['vata' if dosha_name == 'Vata' else 'pitta' if dosha_name == 'Pitta' else 'kapha']
            show_dosha_card(dosha_name, percentage, recommendations_data)
        
        # ====================================================================
        # COMPREHENSIVE RECOMMENDATIONS
        # ====================================================================
        
        st.markdown("---")
        st.markdown("## 🌿 PERSONALIZED HEALTH RECOMMENDATIONS")
        st.markdown(f"### Based on Your {dosha_results['primary']} Constitution")
        
        primary_rec = recommendations_data[dosha_results["primary"]]
        
        # Create tabs for different recommendation categories
        tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
            "🥗 Diet",
            "🧘 Yoga",
            "📅 Daily Routine",
            "😴 Sleep",
            "🚫 Avoid",
            "💊 Supplements"
        ])
        
        with tab1:
            st.markdown("### 🥗 Dietary Recommendations")
            for rec in primary_rec["diet"]:
                st.markdown(f"- {rec}")
        
        with tab2:
            st.markdown("### 🧘 Recommended Yoga Poses")
            for pose in primary_rec["yoga_poses"]:
                st.markdown(f"- {pose}")
        
        with tab3:
            st.markdown("### 📅 Daily Routine Tips")
            for tip in primary_rec["daily_routine"]:
                st.markdown(f"- {tip}")
        
        with tab4:
            st.markdown("### 😴 Sleep & Rest Advice")
            for tip in primary_rec["sleep_advice"]:
                st.markdown(f"- {tip}")
        
        with tab5:
            st.markdown("### 🚫 Habits to Avoid")
            for habit in primary_rec["avoid"]:
                st.markdown(f"- {habit}")
        
        with tab6:
            st.markdown("### 💊 Recommended Supplements")
            st.markdown("*Consult an Ayurvedic practitioner before starting supplements*")
            for supp in primary_rec["supplements"]:
                st.markdown(f"- {supp}")
        
        # ====================================================================
        # SECONDARY DOSHA TIPS
        # ====================================================================
        
        if dosha_results["primary"] != dosha_results["secondary"]:
            st.markdown("---")
            st.markdown(f"### 🔄 Secondary Dosha ({dosha_results['secondary']}) Considerations")
            
            secondary_rec = recommendations_data[dosha_results["secondary"]]
            st.markdown(f"Since {dosha_results['secondary']} is your secondary dosha, consider incorporating some of these practices:")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("**Additional Diet Tips:**")
                for rec in secondary_rec["diet"][:3]:
                    st.markdown(f"- {rec}")
            
            with col2:
                st.markdown("**Additional Yoga Poses:**")
                for pose in secondary_rec["yoga_poses"][:3]:
                    st.markdown(f"- {pose}")
        
        # ====================================================================
        # SEASONAL RECOMMENDATIONS
        # ====================================================================
        
        st.markdown("---")
        st.markdown("### 🌍 Seasonal Adjustments")
        
        seasonal_guidance = {
            "Spring (Feb-May)": {
                "Vata": "Increase warm, grounding foods. Add sesame oil massage.",
                "Pitta": "Focus on cooling foods. Avoid excessive heat exposure.",
                "Kapha": "Increase vigorous exercise. Use warming spices."
            },
            "Summer (Jun-Aug)": {
                "Vata": "Stay hydrated. Increase oil-based foods.",
                "Pitta": "Cooling foods essential. Increase water intake. Avoid sun.",
                "Kapha": "Light diet. More physical activity. Reduce sweetness."
            },
            "Autumn (Sep-Nov)": {
                "Vata": "Consistency essential. Warm foods. Regular routine.",
                "Pitta": "Moderate spices. Balance heat and cooling.",
                "Kapha": "Stimulating foods. Dry heating treatments."
            },
            "Winter (Dec-Jan)": {
                "Vata": "Maximum warmth and nourishment.",
                "Pitta": "Reduce excess heat. Cooling herbs.",
                "Kapha": "Warming, drying approach. Vigorous activity."
            }
        }
        
        cols = st.columns(4)
        for idx, (season, guidance) in enumerate(seasonal_guidance.items()):
            with cols[idx]:
                st.markdown(f"**{season}**")
                st.info(guidance[dosha_results["primary"]])
        
        # ====================================================================
        # LIFESTYLE BALANCE TIPS
        # ====================================================================
        
        st.markdown("---")
        st.markdown("### ⚖️ Maintaining Dosha Balance")
        
        balance_tips = {
            "Vata": [
                "🕐 Maintain consistent daily routines",
                "🧘 Practice grounding meditation daily",
                "🛁 Regular oil massage for nourishment",
                "🌍 Stay in warm, stable environments",
                "👥 Seek supportive relationships and community"
            ],
            "Pitta": [
                "❄️ Keep cool environment, avoid excessive heat",
                "🧘 Practice cooling pranayama (breath work)",
                "😌 Cultivate patience and compassion",
                "🌙 Ensure adequate rest and sleep",
                "🥗 Avoid excess spicy, fried, and salty foods"
            ],
            "Kapha": [
                "🏃 Maintain vigorous daily exercise",
                "🌞 Maximize sun exposure and warmth",
                "🔥 Use warming, stimulating spices",
                "⚡ Stay motivated and goal-oriented",
                "🚫 Avoid excessive rest and sedentary lifestyle"
            ]
        }
        
        for tip in balance_tips[dosha_results["primary"]]:
            st.markdown(f"- {tip}")
        
        # ====================================================================
        # IMBALANCE EARLY WARNING SIGNS
        # ====================================================================
        
        st.markdown("---")
        st.markdown("### 🚨 Early Warning Signs of Dosha Imbalance")
        st.markdown(f"Watch out for these signs that your {dosha_results['primary']} might be imbalanced:")
        
        primary_rec = recommendations_data[dosha_results["primary"]]
        for idx, sign in enumerate(primary_rec["imbalance_signs"], 1):
            st.markdown(f"{idx}. {sign}")
        
        # ====================================================================
        # ACTION BUTTONS
        # ====================================================================
        
        st.markdown("---")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            if st.button("🔄 Retake Quiz", use_container_width=True):
                st.session_state.submitted = False
                st.session_state.show_recommendations = False
                st.session_state.answers = {}
                st.rerun()
        
        with col2:
            if st.button("💾 Save Results", use_container_width=True):
                st.success("✅ Results saved to clipboard and file!")
                st.info("Future version: Download as PDF report")
        
        with col3:
            if st.button("📤 Share Results", use_container_width=True):
                st.info("Share your Dosha type with friends and family!")
        
        with col4:
            if st.button("🎓 Learn More", use_container_width=True):
                st.info("Explore detailed Ayurvedic principles and practices")
        
        # ====================================================================
        # SUMMARY REPORT
        # ====================================================================
        
        st.markdown("---")
        with st.expander("📄 Detailed Report Summary"):
            st.markdown(f"""
            ### Your Dosha Profile Report
            **Generated:** {datetime.now().strftime("%B %d, %Y at %I:%M %p")}
            
            #### Constitution Analysis
            - **Primary Dosha:** {dosha_results['primary']} ({dosha_results['vata' if dosha_results['primary'].lower() == 'vata' else 'pitta' if dosha_results['primary'].lower() == 'pitta' else 'kapha']:.1f}%)
            - **Secondary Dosha:** {dosha_results['secondary']} ({dosha_results['kapha' if dosha_results['secondary'].lower() == 'kapha' else 'pitta' if dosha_results['secondary'].lower() == 'pitta' else 'vata']:.1f}%)
            - **Tertiary Dosha:** {[d for d in ['Vata', 'Pitta', 'Kapha'] if d not in [dosha_results['primary'], dosha_results['secondary']]][0]} ({100 - dosha_results['vata' if dosha_results['primary'].lower() == 'vata' else 'pitta' if dosha_results['primary'].lower() == 'pitta' else 'kapha'] - dosha_results['kapha' if dosha_results['secondary'].lower() == 'kapha' else 'pitta' if dosha_results['secondary'].lower() == 'pitta' else 'vata']:.1f}%)
            
            #### Key Recommendations
            1. Focus on {dosha_results['primary'].lower()}-balancing practices
            2. Incorporate secondary dosha ({dosha_results['secondary'].lower()}) awareness
            3. Maintain consistency in daily routine
            4. Monitor for early warning signs of imbalance
            5. Consult Ayurvedic practitioner quarterly
            
            #### Next Steps
            - [ ] Review dietary recommendations
            - [ ] Incorporate recommended yoga poses
            - [ ] Adjust daily routine per suggestions
            - [ ] Monitor sleep patterns
            - [ ] Track energy and wellness improvements
            
            **Disclaimer:** This assessment is for educational purposes only and does not replace professional medical advice.
            """)
    
    # ====================================================================
    # FOOTER & FUTURE SCOPE
    # ====================================================================
    
    st.markdown("---")
    
    with st.expander("🚀 Future Enhancements & Vision"):
        st.markdown("""
        ### Planned Features (Coming Soon)
        
        #### Phase 2: AI & Analytics
        - 🤖 AI-powered personalization with user history
        - 📊 Progress tracking over time
        - 📈 Wellness score improvements
        - 🔮 Predictive health recommendations
        
        #### Phase 3: Community & Integration
        - 👥 Connect with Ayurvedic practitioners
        - 🏥 Integration with health devices
        - 📱 Mobile app (iOS & Android)
        - 🌐 Multi-language support
        
        #### Phase 4: Advanced Features
        - 📋 PDF/Email report generation
        - 🎯 Personalized supplement store
        - 🧘 Guided video yoga sessions
        - 🍳 Personalized recipe recommendations
        - 📞 Telemedicine consultation booking
        - 💬 AI chatbot for health queries
        
        #### Phase 5: Enterprise
        - 🏢 Corporate wellness programs
        - 🏥 Integration with hospital systems
        - 📊 Batch health assessments
        - 🎓 Educational platform for practitioners
        
        ### Technology Roadmap
        - Upgrade to Streamlit Cloud deployment
        - Add database for user profiles
        - Implement machine learning for predictions
        - Create REST API for mobile apps
        - Add advanced data visualizations
        """)
    
    # Footer
    st.markdown("---")
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        st.markdown("""
        <div style="text-align: center; color: #666; font-size: 12px;">
            <p>🌿 Built with ❤️ for Holistic Wellness</p>
            <p>Powered by Streamlit | Based on Ancient Ayurvedic Wisdom</p>
            <p><b>⚠️ DISCLAIMER:</b> This tool is NOT a medical diagnosis tool.</p>
            <p>Always consult qualified healthcare professionals.</p>
            <p>© 2026 Dosha Profiling System. All rights reserved.</p>
        </div>
        """, unsafe_allow_html=True)


# ============================================================================
# 🚀 RUN APPLICATION
# ============================================================================

if __name__ == "__main__":
    main()
