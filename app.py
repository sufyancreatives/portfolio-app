import streamlit as st
import pandas as pd
import json
from pathlib import Path
import os 
# Page config
st.set_page_config(
    page_title="Professional Portfolio", 
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS - Glassmorphism & Modern Design
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
* { font-family: 'Inter', sans-serif; }
    
:root {
    --glass-bg: rgba(255, 255, 255, 0.1);
    --glass-border: rgba(255, 255, 255, 0.2);
    --gradient-primary: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    --gradient-secondary: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
    --shadow: 0 8px 32px rgba(31, 38, 135, 0.37);
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, rgba(20,20,40,1) 0%, rgba(40,40,70,1) 100%);
    backdrop-filter: blur(10px);
}

.main .block-container {
    background: linear-gradient(135deg, #0f0f23 0%, #1a1a2e 50%, #16213e 100%);
    padding-top: 2rem;
}

.stApp { background: #0a0a15; }

.card {
    background: rgba(255, 255, 255, 0.05);
    backdrop-filter: blur(20px);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 20px;
    padding: 2rem;
    margin: 1rem 0;
    transition: all 0.3s ease;
    box-shadow: var(--shadow);
}

.card:hover {
    transform: translateY(-10px);
    box-shadow: 0 20px 40px rgba(0,0,0,0.3);
    border-color: rgba(255,255,255,0.3);
}

.btn-primary {
    background: var(--gradient-primary);
    border: none;
    border-radius: 12px;
    padding: 12px 24px;
    font-weight: 600;
    transition: all 0.3s ease;
}

.btn-primary:hover { transform: scale(1.05); }

.skill-bar {
    background: rgba(255,255,255,0.1);
    border-radius: 10px;
    height: 8px;
    margin: 8px 0;
}

.skill-progress {
    background: var(--gradient-primary);
    height: 100%;
    border-radius: 10px;
    transition: width 2s ease;
}
</style>
""", unsafe_allow_html=True)

# Load data
@st.cache_data
def load_data():
    with open("projects.json") as f:
        return json.load(f)

projects = load_data()

# Theme toggle
theme = st.sidebar.selectbox("🎨 Theme", ["Dark", "Light"], index=0)
if theme == "Light":
    st.markdown("<style>.main .block-container {background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);}</style>", unsafe_allow_html=True)

# Sidebar Navigation
with st.sidebar:
    st.markdown("## 🚀 Portfolio")
    st.markdown("---")
    page = st.selectbox("📂 Sections", 
                       ["👤 About", "💼 Projects", "⭐ Skills", "📈 Experience", "✉️ Contact"],
                       index=0)
    
    st.markdown("---")
    col1, col2 = st.columns(2)
    with col1: st.markdown("[LinkedIn](https://linkedin.com/in/yourname)")
    with col2: st.markdown("[GitHub](https://github.com/yourusername)")
    st.markdown("---")
    st.markdown("**Made ❤️ by Sufyan**")

# Header
st.markdown("""
<div style='text-align: center; margin-bottom: 3rem;'>
    <h1 style='color: #fff; font-size: 3.5rem; margin: 0; font-weight: 700; 
                background: var(--gradient-primary); -webkit-background-clip: text; 
                -webkit-text-fill-color: transparent;'>
        MUHAMMAD SUFYAN
    </h1>
    <p style='color: rgba(255,255,255,0.8); font-size: 1.3rem; margin: 0.5rem 0 2rem 0;'>
             Data Scientist | ML Engineer | Full Stack Developer
    </p>
</div>
""", unsafe_allow_html=True)

# Page Content
if page == "👤 About":
    col1, col2 = st.columns([1, 3])
    
    with col1:
        st.markdown("""
        <div class='card' style='text-align: center;'>
            <img src='profile.jpg' style='width: 250px; height: 250px; border-radius: 50%; 
                    object-fit: cover; border: 5px solid rgba(255,255,255,0.2);'/>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class='card'>
            <h2 style='color: #fff;'>About Me</h2>
            <p style='color: rgba(255,255,255,0.9); line-height: 1.8;'>
                Passionate Data Scientist with 5+ years experience building production ML systems. 
                Specialized in Streamlit applications, financial modeling, and interactive dashboards. 
                Love turning complex data into beautiful, actionable insights.
            </p>
        </div>
        """, unsafe_allow_html=True)

elif page == "💼 Projects":
    st.markdown("<h2 style='color: #fff; text-align: center;'>Featured Projects</h2>", unsafe_allow_html=True)
    
    for project in projects:
        col1, col2 = st.columns([1, 3])
        with col1:
            st.markdown(f"""
            <div class='card' style='height: 200px;'>
                <img src='images/{project["image"]}' style='width: 100%; height: 100%; 
                      object-fit: cover; border-radius: 15px;'/>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class='card'>
                <h3 style='color: #fff; margin-bottom: 1rem;'>{project["title"]}</h3>
                <p style='color: rgba(255,255,255,0.8);'>{project["description"]}</p>
                <div style='margin-top: 1rem;'>
                    <a href='{project["url"]}' target='_blank' class='btn-primary st-button'>View Project</a>
                </div>
            </div>
            """, unsafe_allow_html=True)
        st.markdown("---")

elif page == "⭐ Skills":
    st.markdown("<h2 style='color: #fff; text-align: center;'>Technical Skills</h2>", unsafe_allow_html=True)
    
    skills_data = {
        "Languages": {"Python": 95, "SQL": 85, "JavaScript": 70},
        "Frameworks": {"Streamlit": 95, "React": 80, "FastAPI": 85},
        "Data Science": {"Pandas": 95, "Scikit-learn": 90, "TensorFlow": 75},
        "Visualization": {"Plotly": 90, "Tableau": 80, "D3.js": 65}
    }
    
    for category, skills in skills_data.items():
        st.markdown(f"### {category}")
        cols = st.columns(3)
        for i, (skill, level) in enumerate(skills.items()):
            with cols[i % 3]:
                st.markdown(f"""
                <div class='card'>
                    <h4 style='color: #fff; margin-bottom: 0.5rem;'>{skill}</h4>
                    <div class='skill-bar'>
                        <div class='skill-progress' style='width: {level}%'></div>
                    </div>
                    <small style='color: rgba(255,255,255,0.7);'>{level}%</small>
                </div>
                """, unsafe_allow_html=True)

elif page == "📈 Experience":
    st.markdown("""
    <div class='card'>
        <h2 style='color: #fff; text-align: center;'>Professional Experience</h2>
        <div style='display: flex; flex-direction: column; gap: 2rem;'>
    </div>
    """, unsafe_allow_html=True)
    
    experiences = [
        {"role": "Senior Data Scientist", "company": "TechCorp", "duration": "2023 - Present", "desc": "Led ML platform development"},
        {"role": "Data Scientist", "company": "DataWorks", "duration": "2021 - 2023", "desc": "Built production dashboards"}
    ]
    
    for exp in experiences:
        st.markdown(f"""
        <div class='card'>
            <h3 style='color: #fff;'>{exp['role']}</h3>
            <p style='color: var(--gradient-primary); font-weight: 600; margin: 0.5rem 0;'>
                {exp['company']} | {exp['duration']}
            </p>
            <p style='color: rgba(255,255,255,0.9);'>{exp['desc']}</p>
        </div>
        """, unsafe_allow_html=True)

elif page == "✉️ Contact":
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("""
        <div class='card'>
            <h3 style='color: #fff;'>Let's Connect</h3>
            <p style='color: rgba(255,255,255,0.8);'>
                📧 sufyancreatives@gmail.com<br>
                📱 +92-312-3738027<br>
                📍 Hyderabad , Pakistan
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        with st.form("contact_form"):
            st.markdown("<h3 style='color: #fff;'>Send Message</h3>", unsafe_allow_html=True)
            name = st.text_input("Full Name", placeholder="Your Name")
            email = st.text_input("Email", placeholder="your.email@domain.com")
            message = st.text_area("Message", placeholder="Tell me about your project...")
            submitted = st.form_submit_button("🚀 Send Message", use_container_width=True)
            
            if submitted:
                st.success("🎉 Message sent successfully! I'll get back to you within 24 hours.")
                st.balloons()

# Footer
st.markdown("""
<div style='text-align: center; padding: 2rem; color: rgba(255,255,255,0.5);'>
    <p>© 2026 MUHAMMAD SUFYAN. Built with <span style='color: #ff6b6b;'>Streamlit</span> & <span style='color: #4ecdc4;'>❤️</span></p>
</div>
""", unsafe_allow_html=True)
