import streamlit as st


def render():
    
    # Landing page CSS
    st.markdown("""
    <style>
        .main-header {
            text-align: center;
            padding: 3rem 2rem;
            background: linear-gradient(135deg, #6848DA 0%, #6D4AE8 50%, #7758E5 100%);
            color: white;
            border-radius: 16px;
            margin-bottom: 2rem;
            box-shadow: 0 10px 40px rgba(109, 74, 232, 0.28);
        }
        .main-header h1 {
            font-size: clamp(2rem, 4vw, 2.8rem);
            font-weight: 700;
            margin-bottom: 0.5rem;
            color: white;
        }
        .main-header h3 {
            color: white;
            line-height: 1.35;
        }
        .main-header p {
            color: white;
            max-width: 42rem;
            margin: 0.5rem auto 0;
            line-height: 1.6;
        }
        .st-key-feature-comprehensive-scoring,
        .st-key-feature-skill-validation,
        .st-key-feature-privacy,
        .st-key-how-steps-upload,
        .st-key-how-steps-analysis,
        .st-key-how-steps-feedback {
            height: 100%;
            box-sizing: border-box;
        }
        [data-testid="stLayoutWrapper"]:has(> .st-key-feature-comprehensive-scoring),
        [data-testid="stLayoutWrapper"]:has(> .st-key-feature-skill-validation),
        [data-testid="stLayoutWrapper"]:has(> .st-key-feature-privacy),
        [data-testid="stLayoutWrapper"]:has(> .st-key-how-steps-upload),
        [data-testid="stLayoutWrapper"]:has(> .st-key-how-steps-analysis),
        [data-testid="stLayoutWrapper"]:has(> .st-key-how-steps-feedback) {
            height: 100%;
        }
    </style>
    """, unsafe_allow_html=True)
    
    # Hero Section
    st.markdown("""
    <div class="main-header">
        <h1>🎯 ATS Resume Scorer</h1>
        <h3>Optimize Your Resume for Applicant Tracking Systems</h3>
        <p>Get instant feedback on your resume's ATS compatibility with AI-powered analysis</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Call-to-Action Button
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button(
            "🚀 Start Analyzing Your Resume",
            use_container_width=True,
            type="primary",
            key="start-analyzing-resume",
        ):
            st.session_state.current_view = 'scorer'
            st.rerun()
    
    st.markdown("---")
    
    # Features Overview
    st.markdown("## ✨ Key Features")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        with st.container(border=True, key="feature-comprehensive-scoring"):
            st.markdown("""
            ### 📊 Comprehensive Scoring
            Get detailed scores across 5 key dimensions:
            - Formatting (20%)
            - Keywords & Skills (25%)
            - Content Quality (25%)
            - Skill Validation (15%)
            - ATS Compatibility (15%)
            """)
    
    with col2:
        with st.container(border=True, key="feature-skill-validation"):
            st.markdown("""
            ### 🔍 Skill Validation
            Verify that your claimed skills are demonstrated in your projects and experience using AI-powered semantic analysis.
            
            **No more empty claims!**
            """)
    
    with col3:
        with st.container(border=True, key="feature-privacy"):
            st.markdown("""
            ### 🔒 Privacy First
            Your resume text may be processed by external services to generate feedback. If history storage is enabled, your results may be saved to your account.

            **Your data is handled thoughtfully.**
            
            """)
    
    st.markdown("---")
    
    # How It Works
    st.markdown("## 🚀 How It Works")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        with st.container(border=True, key="how-steps-upload"):
            st.markdown("""
            #### 1️⃣ Upload Your Resume
            Support for PDF and DOCX formats
            """)
    
    with col2:
        with st.container(border=True, key="how-steps-analysis"):
            st.markdown("""
            #### 2️⃣ AI Analysis
            Our local AI models analyze your resume across multiple dimensions
            """)
    
    with col3:
        with st.container(border=True, key="how-steps-feedback"):
            st.markdown("""
            #### 3️⃣ Get Actionable Feedback
            Receive detailed recommendations to improve your resume
            """)
