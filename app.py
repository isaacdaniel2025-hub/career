import streamlit as st
import pandas as pd
import plotly.express as px
import io
import PyPDF2
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import letter

# ---------------------------
# Page Setup
# ---------------------------

st.set_page_config(page_title="Career AI Elite", layout="wide")

st.title("🚀 Project Path-Finder Elite")
st.subheader("AI-Based Skill Gap Analysis & Career Recommendation Engine")

# ---------------------------
# Load Dataset
# ---------------------------

df = pd.read_csv("careers.csv")
df["Skills"] = df["Skills"].apply(lambda x: x.split(";"))

all_skills = sorted(set(skill.lower() for skills in df["Skills"] for skill in skills))

# ---------------------------
# Input Mode Selection
# ---------------------------

st.subheader("🔎 Select Input Method")

input_mode = st.radio(
    "Choose how you want to provide your skills:",
    ["Manual Skill Selection", "Upload Resume (PDF)"]
)

selected_skills = []

# ---------------------------
# Manual Skill Selection Mode
# ---------------------------

if input_mode == "Manual Skill Selection":

    selected_skills = st.multiselect("Select Your Skills", all_skills)

# ---------------------------
# Resume Upload Mode
# ---------------------------

if input_mode == "Upload Resume (PDF)":

    uploaded_file = st.file_uploader("Upload your resume", type=["pdf"])

    if uploaded_file is not None:
        pdf_reader = PyPDF2.PdfReader(uploaded_file)
        resume_text = ""

        for page in pdf_reader.pages:
            resume_text += page.extract_text()

        resume_text = resume_text.lower()

        for skill in all_skills:
            if skill in resume_text:
                selected_skills.append(skill)

        st.success("Resume processed successfully!")
        st.write("🔎 Extracted Skills:")
        st.write(selected_skills)

# ---------------------------
# AI Roadmap Generator
# ---------------------------

def generate_ai_roadmap(career, missing_skills, readiness_score):

    roadmap = []

    if readiness_score >= 75:
        level = "Advanced"
    elif readiness_score >= 50:
        level = "Intermediate"
    else:
        level = "Beginner"

    roadmap.append(f"🔎 Current Level: {level}")

    roadmap.append("\nPhase 1: Skill Strengthening")
    for skill in missing_skills[:3]:
        roadmap.append(f"- Improve {skill}")

    roadmap.append("\nPhase 2: Project Building")
    roadmap.append(f"- Build 2-3 strong projects in {career}")

    roadmap.append("\nPhase 3: Industry Preparation")
    roadmap.append("- Optimize resume + GitHub")
    roadmap.append("- Practice technical interviews")

    return roadmap

# ---------------------------
# Run Intelligence Engine
# ---------------------------

if st.button("Run Full Career Intelligence"):

    if not selected_skills:
        st.warning("Please provide skills (manual selection or upload resume).")
        st.stop()

    results = []

    for _, row in df.iterrows():

        required_skills = [s.lower() for s in row["Skills"]]

        matched = list(set(selected_skills) & set(required_skills))
        missing = list(set(required_skills) - set(selected_skills))

        match_ratio = len(matched) / len(required_skills)

        readiness_score = round(
            (match_ratio * 60) +
            (row["Demand"] * 2) +
            (row["Trend"] * 2)
        )

        results.append({
            "Career": row["Career"],
            "Category": row["Category"],
            "Match %": round(match_ratio * 100),
            "Readiness Score": readiness_score,
            "Salary": row["Salary"],
            "Matched": matched,
            "Missing": missing
        })

    results_df = pd.DataFrame(results).sort_values(by="Readiness Score", ascending=False)

    st.subheader("📊 Career Intelligence Dashboard")
    st.dataframe(results_df[["Career","Category","Match %","Readiness Score","Salary"]])

    best = results_df.iloc[0]

    # Executive Summary
    st.subheader("🧠 AI Career Summary")

    st.success(f"""
    Recommended Career: **{best['Career']}**
    Match Percentage: {best['Match %']}%
    Readiness Score: {best['Readiness Score']}
    Salary Range: {best['Salary']}
    """)

    # Skill Gaps
    st.subheader("📌 Missing Skills")

    for skill in best["Missing"]:
        st.write(f"• {skill}")

    # AI Roadmap
    st.subheader("🤖 AI-Generated Roadmap")

    roadmap = generate_ai_roadmap(
        best["Career"],
        best["Missing"],
        best["Readiness Score"]
    )

    for step in roadmap:
        st.write(step)

    # Ascending Graph
    st.subheader("📊 Top Career Comparison (Ascending)")

    top10 = results_df.head(10).sort_values(by="Readiness Score", ascending=True)

    fig = px.bar(
        top10,
        x="Career",
        y="Readiness Score",
        color="Category"
    )

    fig.update_layout(xaxis_tickangle=-45)

    st.plotly_chart(fig, use_container_width=True)

    # PDF Download
    st.subheader("📥 Download Career Report")

    if st.button("Generate PDF Report"):

        buffer = io.BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=letter)
        styles = getSampleStyleSheet()
        elements = []

        elements.append(Paragraph("Career AI Report", styles["Heading1"]))
        elements.append(Spacer(1, 12))
        elements.append(Paragraph(f"Recommended Career: {best['Career']}", styles["Normal"]))
        elements.append(Paragraph(f"Match Percentage: {best['Match %']}%", styles["Normal"]))
        elements.append(Paragraph(f"Readiness Score: {best['Readiness Score']}", styles["Normal"]))
        elements.append(Spacer(1, 12))

        elements.append(Paragraph("Missing Skills:", styles["Heading2"]))
        elements.append(Spacer(1, 8))

        for skill in best["Missing"]:
            elements.append(Paragraph(f"- {skill}", styles["Normal"]))

        doc.build(elements)
        buffer.seek(0)

        st.download_button(
            label="Download PDF",
            data=buffer,
            file_name="Career_Report.pdf",
            mime="application/pdf"
        )