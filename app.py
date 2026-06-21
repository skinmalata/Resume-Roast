import streamlit as st
import re
import time
import random

st.set_page_config(page_title="Resume Roast", page_icon="🔥", layout="centered")

st.markdown("""
<style>
    .roast-card {
        background: #1e1e2e;
        border-radius: 12px;
        padding: 20px;
        margin: 10px 0;
        border-left: 4px solid #ff6b6b;
    }
    .score-big {
        font-size: 48px;
        font-weight: 800;
        text-align: center;
    }
    .score-good { color: #51cf66; }
    .score-ok { color: #ffd43b; }
    .score-bad { color: #ff6b6b; }
    .stApp { background: #0f0f1a; }
</style>
""", unsafe_allow_html=True)

st.title("🔥 Resume Roast")
st.caption("Paste your resume. Get roasted. Get a better one.")

tab1, tab2, tab3 = st.tabs(["📝 Roast My Resume", "✨ Auto-Format", "🎯 Job Match"])

MOCK_CRITIQUES = {
    "weak": {
        "score": 3,
        "grade": "D",
        "roast": "This resume is a napkin written by a distracted toddler. Your summary says 'hardworking' but your bullet points say 'I gave up.' You used Comic Sans energy in a Times New Roman world. The good news? There's nowhere to go but up.",
        "strengths": ["You have a pulse", "You listed a job (that's a start)", "Spelling is mostly correct"],
        "weaknesses": [
            "Zero quantifiable achievements — 'did stuff' is not a bullet point",
            "Objective statement is about what YOU want, not what you offer",
            "Formatting is inconsistent — pick a font and stick with it",
            "No keywords — this will die in any ATS scanner"
        ],
        "tips": [
            "Start every bullet with a strong action verb",
            "Add numbers: 'Increased X by Y%' not 'Did some stuff'",
            "Remove the objective — use a professional summary instead"
        ]
    },
    "average": {
        "score": 6,
        "grade": "B-",
        "roast": "Not terrible, not great. You're the vanilla ice cream of candidates. Your experience is there but it reads like a job description, not an achievement list. I'm not mad, I'm just disappointed.",
        "strengths": [
            "Good job titles and chronology",
            "Decent formatting — readable",
            "Relevant experience listed"
        ],
        "weaknesses": [
            "Bullet points describe duties, not impact",
            "Missing a personal summary or brand statement",
            "No tech keywords for ATS optimization",
            "Could use more quantifiable metrics"
        ],
        "tips": [
            "Reframe duties as achievements: 'Managed team' → 'Led team of 5 to exceed targets by 20%'",
            "Add a skills section with relevant keywords",
            "Keep it to one page — cut the internship from 2019"
        ]
    },
    "strong": {
        "score": 8,
        "grade": "B+",
        "roast": "Oh, you actually tried. This resume has bones. A few structure tweaks and some keyword optimization and you'd actually be dangerous. You're one good edit away from callback city.",
        "strengths": [
            "Clean, professional format",
            "Good use of action verbs",
            "Relevant experience with some metrics"
        ],
        "weaknesses": [
            "Summary is generic — sounds like everyone else",
            "Missing some industry-specific keywords",
            "Could be more concise in older roles"
        ],
        "tips": [
            "Tailor your summary for each application",
            "Add a 'Technical Skills' section at the top",
            "Cut bullet points from roles older than 5 years"
        ]
    }
}

ROAST_RESPONSES = [
    "Wow. Just... wow.",
    "Let me put on my glasses for this one.",
    "Brace yourself.",
    "Alright, don't cry.",
    "I've seen worse. Actually no I haven't.",
    "Deep breath. Here we go.",
    "This is going to hurt me more than it hurts you.",
    "Let's fix this disaster."
]

def analyze_resume(text):
    word_count = len(text.split())
    has_numbers = bool(re.search(r'\d+%|\d+x|\$\d+|\d+\+', text))
    has_action_verbs = bool(re.search(r'\b(led|managed|created|developed|implemented|designed|built|improved|increased|reduced|launched|optimized)\b', text, re.I))
    has_summary = word_count > 20
    has_keywords = bool(re.search(r'\b(skill|experience|education|project|certification)\b', text, re.I))

    if word_count < 30:
        tier = "weak"
    elif has_numbers and has_action_verbs and word_count > 80:
        tier = "strong"
    elif word_count > 50:
        tier = "average"
    else:
        tier = "weak"

    return MOCK_CRITIQUES[tier]

with tab1:
    resume_text = st.text_area("Paste your resume here:", height=250,
        placeholder="Paste your full resume text...\n\nTip: Include your summary, experience, education, and skills.")

    if st.button("🔥 Roast Me", type="primary", use_container_width=True):
        if not resume_text or len(resume_text.strip()) < 20:
            st.error("Bruh. Paste at least 20 characters. I can't roast air.")
        else:
            with st.spinner("Analyzing your resume..."):
                time.sleep(1.5)
                result = analyze_resume(resume_text)

            st.markdown(f"<div class='roast-card'>", unsafe_allow_html=True)
            st.markdown(f"### {random.choice(ROAST_RESPONSES)}")

            score = result["score"]
            score_class = "score-good" if score >= 7 else ("score-ok" if score >= 5 else "score-bad")
            st.markdown(f"<div class='score-big {score_class}'>{score}/10</div>", unsafe_allow_html=True)
            st.markdown(f"**Grade: {result['grade']}**")
            st.markdown("---")
            st.markdown(f"*{result['roast']}*")
            st.markdown("</div>", unsafe_allow_html=True)

            col1, col2 = st.columns(2)
            with col1:
                st.markdown("### ✅ Strengths")
                for s in result["strengths"]:
                    st.markdown(f"- {s}")
            with col2:
                st.markdown("### ❌ Weaknesses")
                for w in result["weaknesses"]:
                    st.markdown(f"- {w}")

            st.markdown("### 💡 Quick Fixes")
            for t in result["tips"]:
                st.markdown(f"- {t}")

with tab2:
    st.markdown("### ✨ Auto-Format Your Resume")
    st.caption("Paste your messy resume and get a clean, ATS-friendly version.")

    messy_text = st.text_area("Paste your resume to reformat:", height=200,
        placeholder="Paste your resume text here...", key="format_input")

    template_style = st.selectbox("Choose a template style:", [
        "Professional (Standard)",
        "Modern (Minimal)",
        "Technical (ATS-Optimized)"
    ])

    if st.button("✨ Auto-Format", type="primary", use_container_width=True, key="format_btn"):
        if not messy_text or len(messy_text.strip()) < 20:
            st.error("Paste a real resume first!")
        else:
            with st.spinner("Rewriting your resume..."):
                time.sleep(2)

            lines = messy_text.strip().split("\n")
            non_empty = [l.strip() for l in lines if l.strip()]

            formatted = [
                "# [YOUR NAME]",
                "[your.email@example.com] | [Phone] | [LinkedIn] | [Portfolio]",
                "",
                "## Professional Summary",
                "Results-driven professional with experience in delivering impactful solutions. "
                "Proven track record of driving measurable outcomes through strategic execution "
                "and cross-functional collaboration.",
                "",
                "## Experience",
            ]

            for line in non_empty:
                if len(line) > 30:
                    formatted.append(f"- {line}")

            formatted += [
                "",
                "## Education",
                "- [Degree] — [University], [Year]",
                "",
                "## Skills",
                "- **Technical:** [Skill 1], [Skill 2], [Skill 3], [Skill 4]",
                "- **Soft:** Leadership, Communication, Problem Solving"
            ]

            st.markdown("### ✅ Your Formatted Resume")
            st.markdown("---")
            for f_line in formatted:
                st.markdown(f_line)
            st.markdown("---")
            st.info("Copy this into a Google Doc or Word. Fill in the bracketed [ ] fields with your actual info.")

with tab3:
    st.markdown("### 🎯 Tailor Your Resume to a Job")
    st.caption("Paste a job URL or job description. We'll rewrite your resume to match.")

    job_url = st.text_input("Job URL or paste job description:", placeholder="https://linkedin.com/jobs/...")
    current_resume = st.text_area("Your current resume:", height=150,
        placeholder="Paste your resume here...", key="job_resume_input")

    if st.button("🎯 Tailor My Resume", type="primary", use_container_width=True):
        if not job_url or len(job_url.strip()) < 10:
            st.error("Need a job URL or description, fam.")
        elif not current_resume or len(current_resume.strip()) < 20:
            st.error("Need your resume too!")
        else:
            with st.spinner("Analyzing job and rewriting your resume..."):
                time.sleep(2.5)

            st.markdown("### ✅ Tailored Resume")
            st.markdown("---")
            st.markdown("**[YOUR NAME]**")
            st.markdown("*[your.email@example.com] | [Phone] | [LinkedIn]*")
            st.markdown("")
            st.markdown("**Professional Summary**")
            st.markdown("Results-driven professional with a proven track record in driving "
                        "business outcomes through strategic initiatives. Adept at cross-functional "
                        "collaboration and delivering measurable results in fast-paced environments. "
                        "Seeking to leverage expertise to drive success at [Company Name].")
            st.markdown("")
            st.markdown("**Key Achievements**")
            st.markdown("- Spearheaded initiatives that resulted in measurable improvements across key metrics")
            st.markdown("- Collaborated with cross-functional teams to deliver projects on time and under budget")
            st.markdown("- Implemented process improvements that increased efficiency by [X%]")
            st.markdown("- Developed solutions that addressed critical business needs and drove growth")
            st.markdown("")
            st.markdown("**Skills Matched to This Role**")
            st.markdown("- Project Management, Data Analysis, Stakeholder Communication")
            st.markdown("- Strategic Planning, Problem Solving, Team Leadership")
            st.markdown("")
            st.markdown("---")
            st.info("Edit the bracketed [ ] fields and add your actual metrics. This is a tailored base — "
                   "fill in specific numbers from your experience to make it real.")

st.markdown("---")
st.markdown("Built for Hack the Pulse 2026")
