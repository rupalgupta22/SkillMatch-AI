from html import escape
from io import BytesIO

import streamlit as st
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt, RGBColor


def _build_docx(template_text: str) -> bytes:
    document = Document()
    section = document.sections[0]
    section.top_margin = Inches(0.65)
    section.bottom_margin = Inches(0.65)
    section.left_margin = Inches(0.75)
    section.right_margin = Inches(0.75)

    normal_style = document.styles["Normal"]
    normal_style.font.name = "Arial"
    normal_style.font.size = Pt(10)
    normal_style.font.color.rgb = RGBColor(0, 0, 0)
    normal_style.paragraph_format.space_after = Pt(4)

    heading_style = document.styles["Heading 2"]
    heading_style.font.name = "Arial"
    heading_style.font.size = Pt(11)
    heading_style.font.bold = True
    heading_style.font.color.rgb = RGBColor(79, 70, 229)
    heading_style.paragraph_format.space_before = Pt(10)
    heading_style.paragraph_format.space_after = Pt(4)

    for index, line in enumerate(template_text.splitlines()):
        if not line:
            continue
        if index == 0:
            paragraph = document.add_paragraph()
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = paragraph.add_run(line)
            run.bold = True
            run.font.name = "Arial"
            run.font.size = Pt(18)
            run.font.color.rgb = RGBColor(79, 70, 229)
        elif index == 1:
            paragraph = document.add_paragraph()
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            paragraph.add_run(line)
        elif line.isupper() and not line.startswith("["):
            document.add_paragraph(line, style="Heading 2")
        elif line.startswith("- "):
            document.add_paragraph(line[2:], style="List Bullet")
        else:
            document.add_paragraph(line)

    output = BytesIO()
    document.save(output)
    return output.getvalue()


def _build_template_preview_html(template_text: str) -> str:
    preview_lines = []
    for index, line in enumerate(template_text.splitlines()):
        if not line:
            preview_lines.append('<div style="height: 0.6em"></div>')
        elif index == 0:
            preview_lines.append(
                f'<div style="color: #4f46e5; font-size: 1.35em; '
                f'font-weight: 700; text-align: center">{escape(line)}</div>'
            )
        elif index == 1:
            preview_lines.append(
                f'<div style="color: #000000; text-align: center">{escape(line)}</div>'
            )
        elif line.isupper() and not line.startswith("["):
            preview_lines.append(
                f'<div style="color: #4f46e5; font-weight: 700; '
                f'margin-top: 0.7em">{escape(line)}</div>'
            )
        elif line.startswith("- "):
            preview_lines.append(
                f'<div style="color: #000000; padding-left: 1em">'
                f'&bull; {escape(line[2:])}</div>'
            )
        else:
            preview_lines.append(
                f'<div style="color: #000000">{escape(line)}</div>'
            )
    return (
        '<div style="background: #ffffff; border: 1px solid #dddddd; '
        'border-radius: 0.5em; padding: 1.5em; color: #000000">'
        + "".join(preview_lines)
        + "</div>"
    )


def render(*, show_page_header: bool = True) -> None:
    if show_page_header:
        st.title("📄 Resume Templates")
    else:
        st.markdown("---")
        st.markdown("## 📄 Resume Templates")

    st.info(
        "Keep your final resume single-column and text-based, and include only skills "
        "and achievements that accurately reflect your experience."
    )

    templates = [
        {
            "title": "Entry-Level",
            "filename": "ats_resume_template_entry_level.txt",
            "content": """[FULL NAME]
[City, State] | [Email] | [Phone] | [LinkedIn] | [Portfolio]

PROFESSIONAL SUMMARY
[Briefly describe your target role, strongest skills, and relevant experience.]

EDUCATION
[Degree or program] | [School] | [Graduation date]
[Relevant coursework or academic achievement, if applicable]

EXPERIENCE
[Role] | [Organization] | [Dates]
[Describe a contribution and its result.]

PROJECTS
[PROJECT NAME] | [Tools or technologies] | [Date]
[Describe what you built or contributed, using an action verb.]
[Add a measurable result or outcome, if available.]

SKILLS
[Skill 1] | [Skill 2] | [Skill 3] | [Tools or technologies]

HACKATHONS
[Hackathon name] | [Organizer] | [Year]
[Describe your contribution, project, or result.]

CERTIFICATIONS / RESEARCH PAPERS
[Certification] | [Issuing organization] | [Year]
[Paper title] | [Journal or conference] | [Year]
[Authors, DOI, or publication link]""",
        },
        {
            "title": "Experienced Professional",
            "filename": "ats_resume_template_professional.txt",
            "content": """[FULL NAME]
[City, State] | [Email] | [Phone] | [LinkedIn] | [Portfolio]

PROFESSIONAL SUMMARY
[Summarize your experience, areas of expertise, and the value you bring to the target role.]

EDUCATION
[Degree] | [Institution] | [Graduation year]

PROFESSIONAL EXPERIENCE
[Job Title] | [Company] | [Location] | [Dates]
[Action verb] [what you did] to [measurable outcome].
[Describe relevant responsibility, project, or achievement.]

[Previous Job Title] | [Company] | [Location] | [Dates]
[Action verb] [what you did] to [measurable outcome].
[Describe another relevant achievement.]

PROJECTS
[Project name] | [Tools or technologies] | [Date]
[Describe a relevant project and your contribution.]
[Include a measurable result, if available.]

CORE SKILLS
[Skill 1] | [Skill 2] | [Skill 3] | [Tools or technologies]

HACKATHONS
[Hackathon name] | [Organizer] | [Year]
[Describe your contribution, project, or result.]

CERTIFICATIONS / RESEARCH PAPERS
[Certification] | [Issuing organization] | [Year]
[Paper title] | [Journal or conference] | [Year]
[Authors, DOI, or publication link]""",
        },
        {
            "title": "Career Change",
            "filename": "ats_resume_template_career_change.txt",
            "content": """[FULL NAME]
[City, State] | [Email] | [Phone] | [LinkedIn] | [Portfolio]

PROFESSIONAL SUMMARY
[Connect your previous experience and transferable strengths to the target role.]

EDUCATION AND TRAINING
[Degree, course, or program] | [Institution] | [Year]

RELEVANT EXPERIENCE
[Job Title] | [Company] | [Dates]
[Highlight accomplishments that relate to your target role.]
[Use measurable results where available.]

RELEVANT PROJECTS
[PROJECT NAME] | [Tools or technologies] | [Date]
[Show how you applied a transferable or newly learned skill.]
[Describe the result or value of the work.]

TRANSFERABLE SKILLS
[Relevant skill 1] | [Relevant skill 2] | [Relevant skill 3]

HACKATHONS
[Hackathon name] | [Organizer] | [Year]
[Describe your contribution, project, or result.]

CERTIFICATIONS / RESEARCH PAPERS
[Certification] | [Issuing organization] | [Year]
[Paper title] | [Journal or conference] | [Year]
[Authors, DOI, or publication link]""",
        },
    ]

    template_tabs = st.tabs([template["title"] for template in templates])
    for tab, template in zip(template_tabs, templates):
        with tab:
            st.caption("Preview the template or download it as a Word document or text file.")
            word_col, text_col = st.columns(2)
            with word_col:
                st.download_button(
                    "Download Word (.docx)",
                    data=_build_docx(template["content"]),
                    file_name=template["filename"].replace(".txt", ".docx"),
                    mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                    use_container_width=True,
                    key=f"download_word_{template['filename']}",
                )
            with text_col:
                st.download_button(
                    "Download TXT",
                    data=template["content"],
                    file_name=template["filename"],
                    mime="text/plain",
                    use_container_width=True,
                    key=f"download_{template['filename']}",
                )
            st.markdown("#### Preview")
            st.markdown(
                _build_template_preview_html(template["content"]),
                unsafe_allow_html=True,
            )
