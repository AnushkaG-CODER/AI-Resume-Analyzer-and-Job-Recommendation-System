import re
import streamlit as st
import pandas as pd
import altair as alt

from resume_parser import extract_resume_text
from skill_extractor import extract_skills
from job_matcher import match_resume_with_jobs
from roadmap_generator import generate_learning_roadmap
from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    KeepTogether
)


def extract_candidate_details(resume_text):

    # Preserve individual lines
    lines = [
        line.strip()
        for line in resume_text.splitlines()
        if line.strip()
    ]

    candidate_name = "Not identified"

    # Common words that indicate the beginning of a job headline
    headline_patterns = [
        r"entry[\s-]*level",
        r"junior",
        r"senior",
        r"experienced",
        r"professional",
        r"aspiring",
        r"cloud engineer",
        r"software engineer",
        r"data analyst",
        r"data scientist",
        r"machine learning engineer",
        r"web developer",
        r"python developer",
        r"frontend developer",
        r"backend developer",
        r"full stack developer",
        r"cybersecurity analyst",
        r"network engineer"
    ]

    headline_regex = re.compile(
        "|".join(headline_patterns),
        re.IGNORECASE
    )

    # Search the first few lines for the candidate name
    for line in lines[:12]:

        # Remove the job headline if it is joined to the name
        headline_match = headline_regex.search(line)

        if headline_match:
            line = line[:headline_match.start()].strip()

        # Remove unwanted punctuation around the name
        line = line.strip(" :-|,.")

        words = line.split()

        # Candidate name should contain 2 to 4 words
        if not 2 <= len(words) <= 4:
            continue

        # Reject lines containing numbers or contact information
        if any(char.isdigit() for char in line):
            continue

        if any(char in line for char in ["@", "/", "\\", "_"]):
            continue

        # Reject common resume section headings
        excluded = {
            "professional summary", "summary",
            "career objective", "objective",
            "profile", "professional profile",
            "about me", "contact",
            "contact details", "technical skills",
            "skills", "education", "work experience",
            "professional experience", "experience",
            "projects", "certifications",
            "achievements", "internships",
            "languages", "declaration", "resume"
        }

        if line.lower() in excluded:
            continue

        # Accept alphabetic names with spaces, initials or hyphens
        if re.fullmatch(
            r"[A-Za-z][A-Za-z'.-]*(?:\s+[A-Za-z][A-Za-z'.-]*){1,3}",
            line
        ):
            candidate_name = line.title()
            break

    # Extract education information
    education = "Not identified"

    for line in lines:
        if re.search(
            r"\b(B\.?Tech|B\.?E\.?|M\.?Tech|M\.?E\.?|"
            r"Bachelor|Master|Diploma|BSc|MSc|Ph\.?D)\b",
            line,
            re.IGNORECASE
        ):
            education = line
            break

    return candidate_name, education


def add_page_footer(canvas, doc):
    canvas.saveState()

    # Footer line
    canvas.setStrokeColor(colors.HexColor("#5426A8"))
    canvas.setLineWidth(1)
    canvas.line(40, 35, A4[0] - 40, 35)

    # Footer text
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#5426A8"))

    canvas.drawString(
        40,
        22,
        "AI Resume Analyzer | Career Guidance Report"
    )

    # Page number
    canvas.drawRightString(
        A4[0] - 40,
        22,
        f"Page {doc.page}"
    )

    canvas.restoreState()


def generate_pdf_report(
    extracted_skills,
    results,
    selected_role,
    score,
    matched_skills,
    missing_skills,
    roadmap,
    candidate_name,
    education,
    resume_filename
):
    buffer = BytesIO()

    pdf = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()
    content = []

    title_style = ParagraphStyle(
        "CustomTitle",
        parent=styles["Title"],
        textColor=colors.HexColor("#5426A8"),
        fontSize=20,
        spaceAfter=15
    )

    heading_style = ParagraphStyle(
        "CustomHeading",
        parent=styles["Heading2"],
        textColor=colors.HexColor("#5426A8"),
        spaceBefore=12,
        spaceAfter=8
    )

    content.append(Paragraph(
        "AI Resume Analyzer and Job Recommendation System",
        title_style
    ))

    content.append(Paragraph(
        "Resume Analysis Report",
        styles["Heading2"]
    ))

    content.append(Spacer(1, 15))

    content.append(Paragraph("Candidate Profile Summary", heading_style))

    profile_data = [
        ["Candidate Name", escape(str(candidate_name))],
        ["Education", escape(str(education))],
        ["Resume File", escape(str(resume_filename))],
        ["Selected Job Role", escape(str(selected_role))]
    ]

    profile_table = Table(
        profile_data,
        colWidths=[130, 320]
    )

    profile_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#5426A8")),
        ("TEXTCOLOR", (0, 0), (0, -1), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE")
    ]))

    content.append(profile_table)
    content.append(Spacer(1, 15))

    content.append(Paragraph("1. Extracted Technical Skills", heading_style))

    for category, skills in extracted_skills.items():
        skill_text = ", ".join(escape(str(skill)) for skill in skills)
        content.append(Paragraph(
            f"<b>{escape(str(category))}:</b> {skill_text or 'None'}",
            styles["BodyText"]
        ))

    content.append(Paragraph("2. Recommended Job Roles", heading_style))

    role_data = [["Job Role", "Estimated Match"]]

    for result in results:
        role_data.append([
            result["job_role"],
            f'{float(result["match_percentage"]):.2f}%'
        ])

    role_table = Table(role_data, colWidths=[300, 150])
    role_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#5426A8")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE")
    ]))

    content.append(role_table)

    content.append(KeepTogether([
        Paragraph("3. Selected Job Role", heading_style),
        Paragraph(
            f"<b>{escape(str(selected_role))}</b> - "
            f"{score:.2f}% estimated match",
            styles["BodyText"]
        )
    ]))

    content.append(Paragraph("4. Matched Skills", heading_style))
    content.append(Paragraph(
        ", ".join(escape(str(skill)) for skill in matched_skills)
        or "None",
        styles["BodyText"]
    ))

    content.append(Paragraph("5. Skills to Improve", heading_style))
    content.append(Paragraph(
        ", ".join(escape(str(skill)) for skill in missing_skills)
        or "None",
        styles["BodyText"]
    ))

    
    content.append(Paragraph("6. Learning Roadmap", heading_style))

    if roadmap:
        for item in roadmap:
            content.append(Paragraph(
                f"<b>{escape(str(item['skill']))}</b>",
                styles["BodyText"]
            ))

            content.append(Paragraph(
                escape(str(item["suggestion"])),
                styles["BodyText"]
            ))

            content.append(Spacer(1, 6))
    else:
        content.append(Paragraph(
            "No additional skills to improve for this selected role. "
            "Continue practising and strengthening your existing skills.",
            styles["BodyText"]
        ))


    content.append(Spacer(1, 15))

    content.append(Paragraph(
        "<b>Responsible AI Note:</b> This report provides estimated "
        "resume-to-job skill matching for career guidance only. "
        "It is not a hiring decision or a guarantee of employment. "
        "Missing keywords do not necessarily mean a person lacks a skill. "
        "Please verify important information.",
        styles["BodyText"]
    ))

    pdf.build(
        content,
        onFirstPage=add_page_footer,
        onLaterPages=add_page_footer
    )

    buffer.seek(0)
    return buffer.getvalue()

# Page configuration
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

# Store analysis results
if "extracted_skills" not in st.session_state:
    st.session_state.extracted_skills = None

if "results" not in st.session_state:
    st.session_state.results = None


# Navy blue theme
st.markdown("""

<style>
/* MAIN BACKGROUND */
.stApp {
    background:
        radial-gradient(ellipse at 15% 15%, rgba(105, 35, 180, 0.22), transparent 40%),
        radial-gradient(ellipse at 85% 75%, rgba(70, 35, 180, 0.18), transparent 40%),
        linear-gradient(135deg, #0B0618, #100B24 55%, #090718);
    color: #F5F0FF;
}

/* SUBTLE CIRCUIT-BOARD BACKGROUND PATTERN */
[data-testid="stAppViewContainer"] {
    background-image:
        radial-gradient(circle, rgba(180, 100, 255, 0.35) 1px, transparent 2px),
        repeating-linear-gradient(
            90deg,
            transparent 0px,
            transparent 79px,
            rgba(150, 75, 255, 0.07) 80px,
            transparent 81px
        ),
        repeating-linear-gradient(
            0deg,
            transparent 0px,
            transparent 79px,
            rgba(150, 75, 255, 0.05) 80px,
            transparent 81px
        );
    background-size: 75px 75px, 180px 180px, 180px 180px;
    background-attachment: fixed;
}

/* MAIN CONTENT */
.stMainBlockContainer {
    position: relative;
    z-index: 1;
}

/* HEADINGS */
h1, h2, h3 {
    color: #F5EFFF !important;
}

/* NORMAL TEXT */
p, label, li {
    color: #E9DFFF;
}

/* WIDGET LABELS */
[data-testid="stWidgetLabel"] {
    color: #E9DFFF !important;
}

/* METRIC CARDS */
[data-testid="stMetric"] {
    background: linear-gradient(135deg, #21123D, #301653);
    padding: 20px;
    border-radius: 15px;
    border: 1px solid rgba(180, 100, 255, 0.35);
    box-shadow: 0 0 18px rgba(130, 50, 220, 0.12);
}

/* METRIC LABEL */
[data-testid="stMetricLabel"] {
    color: #D6B9FF !important;
}

/* METRIC VALUE */
[data-testid="stMetricValue"] {
    color: #C084FC !important;
}

/* BUTTON */
.stButton button {
    background: linear-gradient(90deg, #7928CA, #A855F7);
    color: white;
    border-radius: 10px;
    border: 1px solid #B77BFF;
    padding: 10px 22px;
    font-weight: 600;
    transition: 0.3s ease;
}

/* BUTTON HOVER */
.stButton button:hover {
    background: linear-gradient(90deg, #9333EA, #C084FC);
    color: white;
    box-shadow: 0 0 18px rgba(168, 85, 247, 0.5);
    border: 1px solid #D8B4FE;
}

/* FILE UPLOADER */
[data-testid="stFileUploader"] {
    background: rgba(38, 20, 65, 0.75);
    border: 1px dashed #A855F7;
    border-radius: 14px;
    padding: 15px;
}


/* ===== SELECTED DROPDOWN BOX ===== */

div[data-baseweb="select"] > div {
    background-color: #211236 !important;
    border: 2px solid #A855F7 !important;
    border-radius: 12px !important;
    min-height: 52px !important;
    box-shadow: 0 0 12px rgba(168, 85, 247, 0.25) !important;
}

div[data-baseweb="select"] div {
    color: #F3E8FF !important;
    font-family: "Trebuchet MS", Arial, sans-serif !important;
    font-size: 17px !important;
    font-weight: 600 !important;
}

div[data-baseweb="select"] svg {
    color: #C084FC !important;
    fill: #C084FC !important;
}

/* ===== EXPANDED DROPDOWN MENU ===== */

div[data-baseweb="popover"],
div[data-baseweb="popover"] > div,
div[data-baseweb="menu"],
ul[role="listbox"] {
    background-color: #211236 !important;
    background: #211236 !important;
    border: 1px solid #A855F7 !important;
    border-radius: 12px !important;
}

/* ===== INDIVIDUAL JOB OPTIONS ===== */

div[data-baseweb="popover"] [role="option"],
ul[role="listbox"] [role="option"] {
    background-color: #211236 !important;
    color: #F3E8FF !important;
    font-family: "Trebuchet MS", Arial, sans-serif !important;
    font-size: 16px !important;
    font-weight: 500 !important;
}

/* HOVER AND SELECTED OPTION */

div[data-baseweb="popover"] [role="option"]:hover,
div[data-baseweb="popover"] [role="option"][aria-selected="true"] {
    background-color: #542080 !important;
    color: #FFFFFF !important;
}

/* DIVIDERS */
hr {
    border-color: rgba(192, 132, 252, 0.3);
}
/* SUCCESS MESSAGE - PREMIUM PURPLE THEME */
div[data-testid="stAlert"],
div[data-testid="stAlert"] > div,
div[data-testid="stAlert"] [role="alert"] {
    background: linear-gradient(
        135deg,
        #24113D,
        #351653
    ) !important;
    background-color: #24113D !important;
    border: 1px solid #C084FC !important;
    border-radius: 14px !important;
    color: #F3E8FF !important;
    box-shadow: 0 0 18px rgba(168, 85, 247, 0.25);
}

/* SUCCESS MESSAGE TEXT */
div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span {
    color: #F3E8FF !important;
    opacity: 1 !important;
    font-size: 16px !important;
    font-weight: 600 !important;
}

/* SUCCESS MESSAGE ICON */
div[data-testid="stAlert"] svg {
    color: #A3E635 !important;
}


/* ===== CONSISTENT PLATFORM TYPOGRAPHY ===== */

/* Main application title */
h1 {
    font-size: 36px !important;
    font-weight: 700 !important;
    line-height: 1.3 !important;
}

/* Main section headings */
h2 {
    font-size: 26px !important;
    font-weight: 650 !important;
    line-height: 1.35 !important;
}

/* Subsection headings */
h3 {
    font-size: 21px !important;
    font-weight: 600 !important;
    line-height: 1.4 !important;
}

/* Normal text and descriptions */
.stMarkdown p,
.stMarkdown li {
    font-size: 16px;
    line-height: 1.6;
}

/* Widget labels */
[data-testid="stWidgetLabel"] p {
    font-size: 15px !important;
    font-weight: 500 !important;
}

/* Captions */
[data-testid="stCaptionContainer"] p {
    font-size: 14px !important;
    line-height: 1.5 !important;
}

/* Metric values */
[data-testid="stMetricValue"] {
    font-size: 28px !important;
    font-weight: 700 !important;
}

/* Metric labels */
[data-testid="stMetricLabel"] {
    font-size: 14px !important;
    font-weight: 500 !important;
}

/* Buttons */
.stButton button {
    font-size: 16px !important;
    font-weight: 600 !important;
}

</style>

""", unsafe_allow_html=True)


# Application heading
st.title("✨ AI Resume Analyzer")
st.write(
    "Analyze your resume, discover suitable job roles "
    "and identify skills you can improve."
)

st.divider()


# Resume upload
st.subheader("📤 Upload Your Resume")


# Upload Resume
uploaded_file = st.file_uploader(
    "Upload your resume in PDF or DOCX format",
    type=["pdf", "docx"]
)

if uploaded_file is not None:

    if uploaded_file.size > 5 * 1024 * 1024:
        st.error("File size must not exceed 5 MB.")

    else:

        if st.button("Analyze My Resume"):

            try:
                with st.spinner("Analyzing your resume..."):

                    # Extract resume text
                    resume_text = extract_resume_text(
                        uploaded_file
                    )
                    # Store resume details for PDF report
                    st.session_state.resume_text = resume_text
                    st.session_state.resume_filename = uploaded_file.name

                    # Store extracted technical skills
                    st.session_state.extracted_skills = extract_skills(
                        resume_text
                    )

                    # Store job matching results
                    st.session_state.results = match_resume_with_jobs(
                        st.session_state.extracted_skills
                    )

                st.success("Resume analyzed successfully!")

            except Exception as e:

                st.session_state.extracted_skills = None
                st.session_state.results = None

                st.error(f"Unable to analyze the resume: {e}")

if st.session_state.results is not None:
    extracted_skills = st.session_state.extracted_skills
    results = st.session_state.results
    st.divider()
            

                
    # Display extracted skills
    st.subheader("🧠 Extracted Technical Skills")

    if extracted_skills:

        st.markdown("""
        <style>
        .skill-category {
            color: #D8B4FE;
            font-size: 17px;
            font-weight: 600;
            margin-top: 15px;
            margin-bottom: 10px;
        }

        .skill-tag {
            display: inline-block;
            background: linear-gradient(135deg, #321653, #542080);
            color: #F3E8FF;
            border: 1px solid #A855F7;
            border-radius: 20px;
            padding: 7px 15px;
            margin: 4px 5px 8px 0;
            font-size: 14px;
            font-weight: 500;
        }
        </style>
        """, unsafe_allow_html=True)

        for category, skills in extracted_skills.items():

            st.markdown(
                f'<div class="skill-category">{category}</div>',
                unsafe_allow_html=True
            )

            skill_tags = "".join(
                [f'<span class="skill-tag">{skill}</span>' for skill in skills]
            )

            st.markdown(
                f'<div>{skill_tags}</div>',
                unsafe_allow_html=True
            )

    else:
        st.warning("No technical skills were identified.")

    st.divider()

    # Display job recommendations
    
    st.subheader("💼 Recommended Job Roles")

    result_data = []

    for result in results:

        result_data.append({
            "Job Role": result["job_role"],
            "Overall Match Score (%)":
                float(result["match_percentage"])
        })

    result_df = pd.DataFrame(
        result_data,
        columns=["Job Role", "Overall Match Score (%)"]
    )

    # Display job recommendations as cards

    if results:
        st.markdown("### ✨ Your Career Matches")

        for start in range(0, len(result_data), 2):

            cols = st.columns(2)

            for offset, col in enumerate(cols):

                index = start + offset

                if index < len(result_data):

                    role = result_data[index]["Job Role"]
                    score = result_data[index]["Overall Match Score (%)"]

                    with col:

                        with st.container(border=True):

                            
                            role_icons = {
                                "Machine Learning Engineer": "🤖",
                                "Data Analyst": "📊",
                                "AI Engineer": "🧠",
                                "Computer Vision Engineer": "🖥️",
                                "NLP Engineer": "💬"
                            }

                            icon = role_icons.get(role, "💼")

                            st.markdown(f"**{icon} {role}**")


                            st.metric(
                                label="Overall Match Score",
                                value=f"{score:.2f}%"
                            )

                            st.progress(
                                max(0.0, min(score, 100.0)) / 100
                            )

    if results:   
        # Display job role comparison chart

        # Job Role Comparison
        st.markdown("### 📊 Job Role Comparison")

        st.caption(
            "Compare overall match scores across different career opportunities."
        )

        # Sort job roles by similarity score
        comparison_df = result_df.sort_values(
            by="Overall Match Score (%)",
            ascending=False
        )

        # Create a customized dark-purple chart
        chart = alt.Chart(comparison_df).mark_bar(
            color="#A855F7",
            cornerRadiusTopLeft=6,
            cornerRadiusTopRight=6
        ).encode(

            x=alt.X(
                "Job Role:N",
                sort="-y",
                title="Job Roles",
                axis=alt.Axis(
                    labelColor="#E9D5FF",
                    titleColor="#D8B4FE",
                    labelAngle=-25,
                    grid=False
                )
            ),

            y=alt.Y(
                "Overall Match Score (%):Q",
                title="Overall Match Score (%)",
                scale=alt.Scale(domain=[0, 100]),
                axis=alt.Axis(
                    labelColor="#E9D5FF",
                    titleColor="#D8B4FE",
                    gridColor="#38234F"
                )
            ),

            tooltip=[
                alt.Tooltip("Job Role:N", title="Job Role"),
                alt.Tooltip(
                    "Overall Match Score (%):Q",
                    title="Overall Match Score",
                    format=".2f"
                )
            ]

        ).properties(
            height=350,
            background="#1D1232"
        ).configure_view(
            stroke="#1D1232"
        ).configure_axis(
            domainColor="#6B4A8A",
            tickColor="#6B4A8A"
        )

        # Display chart
        st.altair_chart(
            chart,
            use_container_width=True,
            theme=None
        )

        # Detailed score table
        with st.expander("📋 View Detailed Score Table"):

            st.dataframe(
                comparison_df,
                use_container_width=True,
                hide_index=True
            )

        st.caption(
            "Note:  Overall matchscores are estimates based on "
            "resume and job-description text. They do not "
            "represent hiring decisions or actual ability."
        )

        st.divider()


    
        # Select a job role
        st.subheader("🎯 Explore a Job Role")

        selected_role = st.selectbox(
            "Choose a job role",
            [r["job_role"] for r in results]
        )

        selected_result = next(
            r for r in results
            if r["job_role"] == selected_role
        )

        # Selected job role score card
        score = float(selected_result["match_percentage"])

        st.markdown(
            f"""
            <div style="
                background: linear-gradient(135deg, #1D1232, #291743);
                border: 1px solid #A855F7;
                border-radius: 16px;
                padding: 20px;
                margin-bottom: 20px;
            ">
                <h3 style="color: #E9D5FF; margin-top: 0;">
                    💼 {selected_role}
                </h3>
                <p style="color: #D8B4FE; font-size: 14px;">
                    Overall Match Score
                </p>
                <h1 style="color: #F3E8FF; margin: 0;">
                    {score:.2f}%
                </h1>
                <div style="
                    background: #39234F;
                    height: 10px;
                    border-radius: 10px;
                    margin-top: 15px;
                    overflow: hidden;
                ">
                    <div style="
                        width: {max(0, min(score, 100))}%;
                        height: 10px;
                        background: linear-gradient(90deg, #7928CA, #C084FC);
                        border-radius: 10px;
                    "></div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        # Get matched and missing skills
        matched_skills = selected_result["matched_skills"]
        missing_skills = selected_result["missing_skills"]

        # Create skill tags
        
        # Create matched skill tags
        matched_tags = "".join(
            f'<span style="display:inline-block; background:#392052; color:#FFFFFF; border:1px solid #A855F7; border-radius:20px; padding:8px 13px; margin:5px 4px; font-size:14px;">{skill}</span>'
            for skill in matched_skills
        )

        # Create missing skill tags
        missing_tags = "".join(
            f'<span style="display:inline-block; background:#40204F; color:#FFFFFF; border:1px solid #C084FC; border-radius:20px; padding:8px 13px; margin:5px 4px; font-size:14px;">{skill}</span>'
            for skill in missing_skills
        )


        # Matched and missing skills cards
        col1, col2 = st.columns(2)

        with col1:
            if not matched_tags:
                matched_tags = '<p style="color:#E9D5FF;">No matched skills found.</p>'

            st.markdown(
                f'<div style="background:linear-gradient(135deg,#1D1232,#291743);border:1px solid #A855F7;border-radius:16px;padding:18px;min-height:170px;"><h3 style="color:#D8B4FE;margin-top:0;">✅ Matched Skills</h3><p style="color:#BBA9D1;font-size:13px;">Skills identified in your resume</p><div style="margin-top:15px;">{matched_tags}</div></div>',
                unsafe_allow_html=True
            )

        with col2:
            if not missing_tags:
                missing_tags = '<p style="color:#E9D5FF;">No missing skills identified.</p>'

            st.markdown(
                f'<div style="background:linear-gradient(135deg,#1D1232,#291743);border:1px solid #C084FC;border-radius:16px;padding:18px;min-height:170px;"><h3 style="color:#E9D5FF;margin-top:0;">📚 Skills to Improve</h3><p style="color:#BBA9D1;font-size:13px;">Skills worth learning for this role</p><div style="margin-top:15px;">{missing_tags}</div></div>',
                unsafe_allow_html=True
            )

        st.divider()

        # Learning roadmap
        st.subheader("🚀 Personalized Learning Roadmap")

        roadmap = generate_learning_roadmap(
            selected_result["missing_skills"]
        )

        if roadmap:

            for index, item in enumerate(roadmap, 1):

                st.markdown(
                    f"**Step {index}: {item['skill'].title()}**"
                )

                suggestion = item["suggestion"].rstrip(" .")
                st.write(suggestion + ".")

                st.markdown("<div style='margin-bottom: 18px;'></div>",
                            unsafe_allow_html=True)
        else:
            st.success(
                "All listed required skills were identified "
                "in your resume!"
            )


        # Download Analysis Report
        st.subheader("📥 Download Your Analysis Report")

        candidate_name, education = extract_candidate_details(
            st.session_state.resume_text
        )

        pdf_report = generate_pdf_report(
            extracted_skills=extracted_skills,
            results=results,
            selected_role=selected_role,
            score=score,
            matched_skills=matched_skills,
            missing_skills=missing_skills,
            roadmap=roadmap,
            candidate_name=candidate_name,
            education=education,
            resume_filename=st.session_state.resume_filename
        )

        st.download_button(
            label="⬇️ Download Analysis Report (PDF)",
            data=pdf_report,
            file_name="resume_analysis_report.pdf",
            mime="application/pdf"
        )


        st.divider()

        st.info(
            "This application provides career guidance "
            "only. Missing keywords do not necessarily mean "
            "you lack the corresponding ability. "
            "Always verify important results."
        )
    else:
        st.warning(
            "No job recommendations are available "
            "because no technical skills were identified."
        )


# PROJECT INFORMATION
st.divider()

with st.expander("ℹ️ About This Project"):
    st.markdown("### 🤖 AI Resume Analyzer and Job Recommendation System")

    st.write(
        "This project analyzes resumes, identifies technical "
        "skills, and recommends suitable job roles by comparing "
        "resume content with predefined job requirements."
    )

    st.markdown("**Key Features**")
    st.markdown("""
    - PDF and DOCX resume extraction
    - Technical skill identification
    - TF-IDF and cosine similarity-based job matching
    - Matched and missing skill identification
    - Personalized learning roadmap
    - Interactive career recommendation dashboard
    """)

    st.markdown("**Technology Stack**")
    st.markdown("""
    - Python
    - Streamlit
    - Scikit-learn
    - Pandas
    - TF-IDF and Cosine Similarity
    """)

    st.info(
        "This application provides career guidance only. "
        "It does not make hiring or rejection decisions. "
        "Similarity scores are estimates and should not be "
        "treated as measures of a person's actual ability."
    )


# FOOTER
st.markdown(
    """
<div style="text-align:center; padding:22px; border-top:1px solid #542080; margin-top:25px;">
    <div style="color:#F3E8FF; font-size:16px; font-weight:600; letter-spacing:0.3px;">
        🤖 AI Resume Analyzer and Job Recommendation System
    </div>
    <div style="color:#C084FC; font-size:14px; font-weight:500; margin-top:8px;">
        Developed by Anushka Gundale
    </div>
</div>
    """,
    unsafe_allow_html=True
)


