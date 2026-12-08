import streamlit as st


def render():
    """Render the resources page"""

    st.title("📚 Resources & Tips")
    st.markdown("Learn how to optimize your resume for ATS systems")

    st.markdown("## 🎯 ATS Optimization Tips")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        ### ✅ Do's
        - Use standard section headings
        - Include relevant keywords from job description
        - Use simple, clean formatting
        - List skills explicitly
        - Quantify achievements with numbers
        - Use standard fonts (Arial, Calibri, Times New Roman)
        - Save as PDF or DOCX
        """)

    with col2:
        st.markdown("""
        ### ❌ Don'ts
        - Avoid tables and text boxes
        - Don't use headers/footers for important info
        - Avoid images and graphics
        - Don't use unusual fonts
        - Avoid columns (use single column layout)
        - Don't keyword stuff
        - Avoid abbreviations without spelling out first
        """)

    st.markdown("---")
    st.markdown("## 🔑 Common ATS Keywords by Industry")

    tab1, tab2, tab3 = st.tabs(["💻 Tech", "💼 Business", "🎨 Creative"])

    with tab1:
        st.markdown("""
        **Software Development:**
        - Programming languages (Python, Java, JavaScript)
        - Frameworks (React, Django, Spring)
        - Tools (Git, Docker, Kubernetes)
        - Methodologies (Agile, Scrum, CI/CD)
        """)

    with tab2:
        st.markdown("""
        **Business & Management:**
        - Project management
        - Stakeholder engagement
        - Budget management
        - Strategic planning
        - Team leadership
        """)

    with tab3:
        st.markdown("""
        **Creative & Design:**
        - Adobe Creative Suite
        - UI/UX Design
        - Wireframing & Prototyping
        - Brand identity
        - Visual communication
        """)

    st.markdown("---")
    st.markdown("""
    ## 💼 Resume Essentials

    **1. Professional Profile:** Keep your contact details, LinkedIn, GitHub, and Portfolio updatded.

    **2. Resume Essentials:** Include education, skills, internship experience, 2–3 relevant projects, measurable achievements and certifications.

    **3. STAR Method:** Explain the **Situation**, your **Task**, the **Action** you took, and the **Result**.

    **4. Interview Preparation:** Practice your introduction, discuss projects confidently, and highlight problem-solving and technical skills.
    """)

    from frontend.views import resume_templates
    resume_templates.render(show_page_header=False)
