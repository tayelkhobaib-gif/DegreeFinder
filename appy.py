import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="DegreeFinder",
    page_icon="🎓",
    layout="wide"
)


# =====================================================
# DEGREEFINDER PREMIUM SAGE THEME
# =====================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');

:root {
    --sage-bg: #F7F4EC;
    --sage-card: #FFFFFF;
    --sage-soft: #EEE8DA;
    --sage: #C6A66B;
    --sage-dark: #263B5A;
    --forest: #172B4D;
    --ink: #263247;
    --muted: #727B89;
    --line: #E8E1D4;
    --gold: #C6A15B;
}
.stApp {
    background: linear-gradient(135deg, #FBF9F4 0%, #F4F0E7 58%, #FAF7F0 100%);
    color: var(--ink);
    font-family: 'DM Sans', sans-serif;
}
[data-testid="stHeader"] { background: rgba(250,248,242,.88); }
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #172B4D 0%, #223B61 100%);
    border-right: 1px solid #314968;
}
[data-testid="stSidebar"] > div { padding-top: 1.6rem; }
[data-testid="stSidebar"] p, [data-testid="stSidebar"] label,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"],
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] { color: #F5F0E5 !important; }
[data-testid="stSidebar"] [data-testid="stRadio"] label:hover { background: rgba(255,255,255,.10); }
[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] { gap: .25rem; }
[data-testid="stSidebar"] h1 {
    color: #F8F3E8;
    font-family: 'Playfair Display', serif;
    font-size: 1.7rem;
}
[data-testid="stSidebar"] [data-testid="stRadio"] label {
    border-radius: 12px;
    padding: 7px 10px;
}
h1, h2, h3 {
    color: var(--forest) !important;
    font-family: 'Playfair Display', Georgia, serif !important;
    letter-spacing: -.35px;
}
h4, h5, h6 { color: var(--sage-dark) !important; }
p, li, label, [data-testid="stMarkdownContainer"] { color: var(--ink); }
[data-testid="stMetric"] {
    background: rgba(255,255,255,.88);
    border: 1px solid var(--line);
    border-radius: 18px;
    padding: 17px 18px;
    box-shadow: 0 5px 18px rgba(43,69,51,.045);
}
[data-testid="stMetricLabel"] { color: var(--muted) !important; font-weight: 600; }
[data-testid="stMetricValue"] { color: var(--forest) !important; font-weight: 700; }
.stButton > button, .stLinkButton > a, [data-testid="stFormSubmitButton"] button {
    border-radius: 12px;
    border: 1px solid #B38D4E;
    background: #20395D;
    color: #FFFFFF !important;
    font-weight: 600;
    transition: all .18s ease;
    padding: .55rem 1rem;
}
.stButton > button:hover, .stLinkButton > a:hover,
[data-testid="stFormSubmitButton"] button:hover {
    background: #172B4D;
    border-color: #C6A15B;
    box-shadow: 0 5px 14px rgba(23,43,77,.18);
    transform: translateY(-1px);
}
div[data-baseweb="select"] > div, div[data-baseweb="input"] > div,
div[data-baseweb="textarea"] > div {
    border-radius: 11px;
    border-color: #E2D8C6;
    background: #FFFFFF;
}
[data-testid="stExpander"] {
    border: 1px solid var(--line);
    border-radius: 14px;
    background: rgba(255,255,255,.78);
}
hr { border-color: var(--line) !important; }
[data-testid="stProgressBar"] > div > div { background: #C6A15B; }
div[data-testid="stAlert"] { border-radius: 13px; }

/* HIGH-CONTRAST LIGHT SURFACES: keep text readable on every card/panel */
:root {
    --panel-bg: #FFFFFF;
    --panel-soft: #F8F6F1;
    --panel-muted: #F1EEE7;
    --ink-strong: #202B3A;
    --ink-secondary: #536174;
}
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"] {
    color: var(--ink-strong) !important;
}
[data-testid="stVerticalBlockBorderWrapper"],
[data-testid="stContainer"],
[data-testid="stExpander"],
[data-testid="stMetric"],
[data-testid="stDataFrame"],
[data-testid="stTable"] {
    background-color: var(--panel-bg) !important;
    color: var(--ink-strong) !important;
}
[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary p,
[data-testid="stExpander"] summary span,
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li,
[data-testid="stMarkdownContainer"] span,
[data-testid="stMarkdownContainer"] strong,
[data-testid="stMarkdownContainer"] em {
    color: var(--ink-strong);
}
[data-testid="stCaptionContainer"],
.stCaption, small {
    color: var(--ink-secondary) !important;
}
[data-testid="stDataFrame"] *,
[data-testid="stTable"] * {
    color: var(--ink-strong) !important;
}
[data-testid="stAlert"] {
    background: #F8F6F1 !important;
    color: var(--ink-strong) !important;
}
[data-testid="stAlert"] p,
[data-testid="stAlert"] span {
    color: var(--ink-strong) !important;
}
div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div,
div[data-baseweb="textarea"] > div {
    background: #FFFFFF !important;
    border: 1px solid #D8D2C7 !important;
}
div[data-baseweb="select"] input,
div[data-baseweb="input"] input,
div[data-baseweb="textarea"] textarea {
    color: #202B3A !important;
    -webkit-text-fill-color: #202B3A !important;
}
[data-baseweb="popover"],
[data-baseweb="menu"],
[role="listbox"],
[role="option"] {
    background: #FFFFFF !important;
    color: #202B3A !important;
}
[role="option"] * {
    color: #202B3A !important;
}
[data-testid="stTabs"] button,
[data-testid="stTabs"] button p {
    color: #344256 !important;
}
[data-testid="stRadio"] label,
[data-testid="stCheckbox"] label {
    color: #263247 !important;
}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
    color: #F8F4EA !important;
}
.stCode, [data-testid="stCode"] {
    background: #F5F3EE !important;
    color: #202B3A !important;
}
.block-container { padding-top: 2.1rem; padding-bottom: 3rem; max-width: 1280px; }
.df-hero {
    position: relative;
    overflow: hidden;
    padding: 38px 42px;
    margin: 8px 0 24px 0;
    border-radius: 26px;
    background: linear-gradient(115deg, #172B4D 0%, #243F66 62%, #3D5676 100%);
    color: #F9FBF6;
    box-shadow: 0 14px 34px rgba(32,60,48,.15);
}
.df-hero:after {
    content: "✳";
    position: absolute;
    right: 45px;
    top: -45px;
    font-size: 220px;
    line-height: 1;
    color: rgba(255,255,255,.07);
}
.df-eyebrow {
    color: #E8D7B4;
    text-transform: uppercase;
    letter-spacing: 2.4px;
    font-size: .72rem;
    font-weight: 700;
}
.df-hero h1 {
    color: #FFFFFF !important;
    font-size: clamp(2rem, 4vw, 3.15rem);
    line-height: 1.12;
    margin: 12px 0;
}
.df-hero p {
    color: #F1EBDD;
    font-size: 1.02rem;
    max-width: 690px;
    line-height: 1.7;
    margin-bottom: 0;
}
.df-pill {
    display: inline-block;
    margin-top: 22px;
    padding: 8px 13px;
    border: 1px solid rgba(255,255,255,.28);
    border-radius: 999px;
    color: #F8F1E3;
    font-size: .82rem;
    background: rgba(255,255,255,.09);
}
.df-section-note {
    color: var(--muted);
    font-size: .94rem;
    margin-top: -8px;
}
@media (max-width: 700px) {
    .df-hero { padding: 28px 24px; border-radius: 20px; }
    .df-hero:after { right: 4px; font-size: 150px; }
    .block-container { padding-left: 1rem; padding-right: 1rem; }
}
</style>
""", unsafe_allow_html=True)

# =====================================================
# SESSION STATE INITIALIZATION
# =====================================================
if "shortlist" not in st.session_state:
    st.session_state.shortlist = []

if "nav_page" not in st.session_state:
    st.session_state.nav_page = "Home"

if "selected_field" not in st.session_state:
    st.session_state.selected_field = "Computing and Technology"

if "selected_degree" not in st.session_state:
    st.session_state.selected_degree = "Computer Science"

# =====================================================
# DEGREE FIELDS
# =====================================================
degree_fields = {
    "Computing and Technology": [
        "Computer Science", "Data Science", "Artificial Intelligence",
        "Software Engineering", "Cyber Security", "Information Technology",
        "Computer Engineering", "Information Systems"
    ],
    "Engineering": [
        "Electrical Engineering", "Mechanical Engineering",
        "Civil Engineering", "Chemical Engineering",
        "Biomedical Engineering", "Aerospace Engineering",
        "Environmental Engineering", "Mechatronics"
    ],
    "Medical and Health Sciences": [
        "Medicine (MBBS/MD)", "Dentistry", "Pharmacy",
        "Nursing", "Doctor of Physical Therapy", "Public Health",
        "Medical Laboratory Sciences", "Nutrition"
    ],
    "Business and Management": [
        "Business Administration", "Accounting and Finance",
        "Marketing", "Human Resource Management",
        "International Business", "Entrepreneurship",
        "Supply Chain Management"
    ],
    "Natural Sciences": [
        "Biology", "Biotechnology", "Chemistry", "Physics",
        "Mathematics", "Statistics", "Environmental Science",
        "Microbiology", "Geology"
    ],
    "Social Sciences": [
        "Psychology", "Sociology", "Political Science",
        "International Relations", "Economics",
        "Mass Communication", "Social Work"
    ],
    "Arts and Humanities": [
        "English Literature", "History", "Philosophy",
        "Fine Arts", "Graphic Design", "Languages",
        "Media Studies", "Music"
    ],
    "Law and Education": [
        "Law", "Education", "Early Childhood Education",
        "Special Education", "Educational Leadership"
    ],
    "Architecture and Agriculture": [
        "Architecture", "Interior Design", "Urban Planning",
        "Agriculture", "Food Science", "Animal Sciences",
        "Forestry", "Landscape Architecture"
    ]
}

# =====================================================
# DEGREE COMPARISON KNOWLEDGE BASE
# =====================================================
degree_comparison_data = {
    "Computer Science": {
        "field": "Computing and Technology",
        "duration": "4 Years",
        "math_level": 85,
        "coding_lab_level": 90,
        "theory_vs_applied": "Balanced (Algorithms, Theory + Systems)",
        "core_subjects": ["Data Structures & Algorithms", "Operating Systems", "Databases", "Computer Networks", "Discrete Math"],
        "career_roles": ["Software Engineer", "Systems Architect", "Full-Stack Developer", "Tech Lead"],
        "best_for": "Students who want broad computing fundamentals and maximum career flexibility across tech."
    },
    "Data Science": {
        "field": "Computing and Technology",
        "duration": "4 Years",
        "math_level": 95,
        "coding_lab_level": 80,
        "theory_vs_applied": "Math & Statistics Heavy + Applied Analytics",
        "core_subjects": ["Probability & Statistics", "Linear Algebra", "Machine Learning", "Data Mining", "Big Data Analytics"],
        "career_roles": ["Data Scientist", "Data Analyst", "ML Engineer", "Business Intelligence Lead"],
        "best_for": "Students who enjoy statistics, finding patterns in data, and predictive modeling."
    },
    "Artificial Intelligence": {
        "field": "Computing and Technology",
        "duration": "4 Years",
        "math_level": 95,
        "coding_lab_level": 85,
        "theory_vs_applied": "Research & Math Intensive + Neural Models",
        "core_subjects": ["Neural Networks & Deep Learning", "Computer Vision", "Natural Language Processing", "Linear Algebra & Calculus", "Reinforcement Learning"],
        "career_roles": ["AI Engineer", "Computer Vision Specialist", "NLP Researcher", "Autonomous Systems Developer"],
        "best_for": "Students fascinated by smart systems, automation, and advanced mathematical modeling."
    },
    "Software Engineering": {
        "field": "Computing and Technology",
        "duration": "4 Years",
        "math_level": 70,
        "coding_lab_level": 95,
        "theory_vs_applied": "Highly Applied (Product Lifecycle & Architecture)",
        "core_subjects": ["Software Design & Architecture", "Quality Assurance & Testing", "DevOps & Cloud", "Project Management", "Web/Mobile Engineering"],
        "career_roles": ["Application Developer", "DevOps Engineer", "Product Manager", "QA Automation Lead"],
        "best_for": "Students who prefer building real-world apps, team workflows, and software products over abstract theory."
    },
    "Cyber Security": {
        "field": "Computing and Technology",
        "duration": "4 Years",
        "math_level": 75,
        "coding_lab_level": 85,
        "theory_vs_applied": "Applied Security, Networking & Cryptography",
        "core_subjects": ["Network Security", "Cryptography", "Ethical Hacking & Penetration Testing", "Digital Forensics", "Operating System Security"],
        "career_roles": ["Security Analyst", "Penetration Tester", "Security Architect", "SOC Engineer"],
        "best_for": "Students who enjoy defense systems, networking, ethical hacking, and risk protection."
    },
    "Electrical Engineering": {
        "field": "Engineering",
        "duration": "4 Years",
        "math_level": 95,
        "coding_lab_level": 75,
        "theory_vs_applied": "Physics & Math Intensive + Hardware Labs",
        "core_subjects": ["Circuit Analysis", "Signals & Systems", "Electromagnetics", "Power Systems", "Embedded Microcontrollers"],
        "career_roles": ["Electrical Design Engineer", "Power Systems Engineer", "Embedded Systems Developer", "Telecom Engineer"],
        "best_for": "Students strong in Physics and Calculus who want to work with electronics, power, or hardware."
    },
    "Mechanical Engineering": {
        "field": "Engineering",
        "duration": "4 Years",
        "math_level": 90,
        "coding_lab_level": 70,
        "theory_vs_applied": "Physics, Thermodynamics & CAD Design",
        "core_subjects": ["Thermodynamics", "Fluid Mechanics", "Solid Mechanics", "CAD/CAM Manufacturing", "Control Systems"],
        "career_roles": ["Mechanical Engineer", "Automotive/Aerospace Designer", "HVAC & Energy Engineer", "Manufacturing Lead"],
        "best_for": "Students who love physical machines, mechanics, energy systems, and industrial design."
    },
    "Biomedical Engineering": {
        "field": "Engineering",
        "duration": "4 Years",
        "math_level": 85,
        "coding_lab_level": 80,
        "theory_vs_applied": "Interdisciplinary (Engineering + Human Biology)",
        "core_subjects": ["Biomechanics", "Medical Imaging", "Biomaterials", "Bioinstrumentation", "Human Physiology"],
        "career_roles": ["Clinical Engineer", "Medical Device Designer", "Biotech R&D Specialist", "Rehab Tech Engineer"],
        "best_for": "Students bridging engineering and medicine without pursuing a clinical MBBS."
    },
    "Medicine (MBBS/MD)": {
        "field": "Medical and Health Sciences",
        "duration": "5 Years + House Job",
        "math_level": 35,
        "coding_lab_level": 90,
        "theory_vs_applied": "Clinical Practice & Life Sciences Intensive",
        "core_subjects": ["Human Anatomy", "Physiology", "Pathology", "Pharmacology", "Clinical Medicine & Surgery"],
        "career_roles": ["Physician / Doctor", "Surgeon", "Medical Specialist", "Clinical Researcher"],
        "best_for": "Students deeply committed to patient care, biology, and long-term clinical training."
    },
    "Pharmacy": {
        "field": "Medical and Health Sciences",
        "duration": "5 Years (Pharm-D)",
        "math_level": 55,
        "coding_lab_level": 85,
        "theory_vs_applied": "Chemistry & Clinical Drug Therapy",
        "core_subjects": ["Pharmacology", "Pharmaceutics", "Medicinal Chemistry", "Clinical Pharmacy", "Pharmacognosy"],
        "career_roles": ["Clinical Pharmacist", "Pharmaceutical R&D Scientist", "Regulatory Affairs Specialist", "Quality Control Manager"],
        "best_for": "Students strong in Chemistry and Biology interested in medicines and healthcare systems."
    },
    "Business Administration": {
        "field": "Business and Management",
        "duration": "4 Years (BBA)",
        "math_level": 60,
        "coding_lab_level": 40,
        "theory_vs_applied": "Case Studies, Leadership & Strategy",
        "core_subjects": ["Organizational Behavior", "Marketing Management", "Financial Accounting", "Operations Management", "Business Strategy"],
        "career_roles": ["Management Consultant", "Brand Manager", "Operations Lead", "Entrepreneur"],
        "best_for": "Students who excel in leadership, communication, and commercial strategy."
    },
    "Accounting and Finance": {
        "field": "Business and Management",
        "duration": "4 Years",
        "math_level": 80,
        "coding_lab_level": 50,
        "theory_vs_applied": "Quantitative Finance, Auditing & Markets",
        "core_subjects": ["Corporate Finance", "Financial Reporting", "Auditing & Taxation", "Investment Analysis", "Econometrics"],
        "career_roles": ["Financial Analyst", "Chartered Accountant / Auditor", "Investment Banker", "Risk Manager"],
        "best_for": "Students who enjoy numbers, financial markets, corporate valuation, and structured rules."
    },
    "Economics": {
        "field": "Social Sciences",
        "duration": "4 Years",
        "math_level": 85,
        "coding_lab_level": 55,
        "theory_vs_applied": "Policy Theory + Quantitative Econometrics",
        "core_subjects": ["Microeconomics", "Macroeconomics", "Econometrics", "Development Economics", "Public Policy"],
        "career_roles": ["Economic Analyst", "Policy Researcher", "Financial Consultant", "Development Specialist"],
        "best_for": "Students curious about how markets, governments, and global trade work using data."
    },
    "Psychology": {
        "field": "Social Sciences",
        "duration": "4 Years",
        "math_level": 50,
        "coding_lab_level": 60,
        "theory_vs_applied": "Behavioral Science, Research & Counseling",
        "core_subjects": ["Cognitive Psychology", "Abnormal Psychology", "Developmental Psychology", "Research Methods & Stats", "Social Psychology"],
        "career_roles": ["Clinical Psychologist", "Organizational/HR Specialist", "Counselor", "UX Researcher"],
        "best_for": "Students fascinated by human behavior, mental health, and behavioral research."
    }
}

# =====================================================
# SIDEBAR NAVIGATION
# =====================================================
st.sidebar.title("🎓 DegreeFinder")
st.sidebar.caption("Academic & University Discovery Platform")

pages = [
    "Home",
    "Degree Recommendations",
    "Degree vs. Degree",
    "University Explorer",
    "Merit Calculator",
    "Admission Predictor"
]
page = st.sidebar.radio(
    "Navigate",
    pages,
    index=pages.index(st.session_state.nav_page)
)
st.session_state.nav_page = page

if st.session_state.shortlist:
    st.sidebar.markdown("---")
    st.sidebar.subheader(f"⭐ Shortlisted ({len(st.session_state.shortlist)})")
    for item in st.session_state.shortlist:
        st.sidebar.write(f"• {item}")
    if st.sidebar.button("Clear Shortlist", use_container_width=True):
        st.session_state.shortlist = []
        st.rerun()

# =====================================================
# ENRICHED UNIVERSITY DATABASE (REAL DATA)
# =====================================================
universities = {
    "Pakistan": {
        "National University of Sciences and Technology (NUST)": {
            "city": "Islamabad", "type": "Public", "qs_rank": "#353",
            "tuition_usd": 2200, "tuition_display": "$1,500 – $2,800 / yr (PKR 400k–750k)",
            "admission": "FSc/A-Levels (min 60%) + NUST Entry Test (NET) or SAT",
            "scholarships": "NUST Need-Based Financial Aid, HEC Ehsaas, Merit Scholarships",
            "website": "https://nust.edu.pk"
        },
        "Lahore University of Management Sciences (LUMS)": {
            "city": "Lahore", "type": "Private", "qs_rank": "#535",
            "tuition_usd": 5200, "tuition_display": "$4,800 – $6,000 / yr (PKR 1.3M–1.6M)",
            "admission": "FSc/A-Levels + LCAT or SAT + Personal Statement",
            "scholarships": "National Outreach Programme (NOP - 100% funded), LUMS Financial Aid",
            "website": "https://lums.edu.pk"
        },
        "Quaid-i-Azam University": {
            "city": "Islamabad", "type": "Public", "qs_rank": "#315",
            "tuition_usd": 700, "tuition_display": "$500 – $900 / yr (PKR 140k–250k)",
            "admission": "FSc/A-Levels (min 50–60%) + Departmental Test / NAT",
            "scholarships": "HEC Need-Based, Bait-ul-Mal, Prime Minister Fee Reimbursement",
            "website": "https://qau.edu.pk"
        },
        "COMSATS University Islamabad": {
            "city": "Islamabad / Multiple Campuses", "type": "Public", "qs_rank": "#651-660",
            "tuition_usd": 1200, "tuition_display": "$900 – $1,500 / yr (PKR 250k–420k)",
            "admission": "FSc/A-Levels (min 50–60%) + NTS NAT Test",
            "scholarships": "COMSATS Merit Scholarships, HEC Need-Based, Kinship Concession",
            "website": "https://comsats.edu.pk"
        },
        "UET Lahore": {
            "city": "Lahore", "type": "Public", "qs_rank": "#801-850",
            "tuition_usd": 900, "tuition_display": "$700 – $1,100 / yr (PKR 190k–300k)",
            "admission": "FSc Pre-Engineering / ICS (min 60%) + ECAT",
            "scholarships": "PEEF Scholarships, HEC Need-Based, UET Merit Fee Waivers",
            "website": "https://uet.edu.pk"
        },
        "FAST National University (NUCES)": {
            "city": "Islamabad / Lahore / Karachi / Peshawar / CFD", "type": "Private", "qs_rank": "Unranked (Top CS in PK)",
            "tuition_usd": 1600, "tuition_display": "$1,400 – $1,800 / yr (PKR 380k–490k)",
            "admission": "FSc/A-Levels (min 50–60%) + FAST NU Test or SAT/NAT",
            "scholarships": "OSAF Financial Loans, Merit Top-3 Position Scholarships, PEEF",
            "website": "https://nu.edu.pk"
        },
        "University of the Punjab": {
            "city": "Lahore", "type": "Public", "qs_rank": "#570",
            "tuition_usd": 500, "tuition_display": "$300 – $750 / yr (PKR 80k–200k)",
            "admission": "FSc/A-Levels + PU Admission Test",
            "scholarships": "PEEF, HEC Need-Based, Punjab University Merit Scholarships",
            "website": "https://pu.edu.pk"
        },
        "Institute of Business Administration (IBA) Karachi": {
            "city": "Karachi", "type": "Public", "qs_rank": "Regional Top Business",
            "tuition_usd": 3800, "tuition_display": "$3,400 – $4,200 / yr (PKR 950k–1.15M)",
            "admission": "FSc/A-Levels (min 60–65%) + IBA Aptitude Test or SAT + Interview",
            "scholarships": "IBA National Talent Hunt Program (NTHP), Need-Based Financial Aid",
            "website": "https://iba.edu.pk"
        },
        "Information Technology University (ITU)": {
            "city": "Lahore", "type": "Public", "qs_rank": "Emerging Tech",
            "tuition_usd": 1400, "tuition_display": "$1,200 – $1,600 / yr (PKR 330k–440k)",
            "admission": "FSc/A-Levels (min 60%) + ITU Admission Test / USAT / SAT",
            "scholarships": "ITU Need-Based Financial Aid, PEEF, Merit Scholarships",
            "website": "https://itu.edu.pk"
        },
        "Aga Khan University": {
            "city": "Karachi", "type": "Private", "qs_rank": "Top Medical in PK",
            "tuition_usd": 9500, "tuition_display": "$8,000 – $11,000 / yr (PKR 2.2M–3.0M)",
            "admission": "FSc Pre-Medical / A-Levels + AKU Admission Test + Multiple Mini Interviews",
            "scholarships": "AKU Need-Sensitive Financial Assistance (covers up to 100% based on need)",
            "website": "https://aku.edu"
        }
    },
    "United States": {
        "Massachusetts Institute of Technology (MIT)": {
            "city": "Cambridge, Massachusetts", "type": "Private", "qs_rank": "#1",
            "tuition_usd": 61990, "tuition_display": "$61,990 / yr",
            "admission": "SAT/ACT required, TOEFL/IELTS, Essays, Recommendations (~4% acceptance)",
            "scholarships": "100% Need-Blind Financial Aid for all students including international",
            "website": "https://mit.edu"
        },
        "Stanford University": {
            "city": "Stanford, California", "type": "Private", "qs_rank": "#3",
            "tuition_usd": 65127, "tuition_display": "$65,127 / yr",
            "admission": "Holistic review, SAT/ACT, Essays, Letters of Recommendation (~4% acceptance)",
            "scholarships": "Need-based financial aid (tuition-free for families earning under $150k)",
            "website": "https://stanford.edu"
        },
        "Harvard University": {
            "city": "Cambridge, Massachusetts", "type": "Private", "qs_rank": "#5",
            "tuition_usd": 59076, "tuition_display": "$59,076 / yr",
            "admission": "SAT/ACT required, Essays, Recommendations (~3.5% acceptance)",
            "scholarships": "100% Need-Blind Aid for international & domestic students",
            "website": "https://harvard.edu"
        },
        "University of California, Berkeley": {
            "city": "Berkeley, California", "type": "Public", "qs_rank": "#12",
            "tuition_usd": 48465, "tuition_display": "$48,465 / yr (Out-of-state / International)",
            "admission": "Test-blind (no SAT/ACT), GPA min 3.4+, PIQ Essays, IELTS 6.5+ / TOEFL 80+",
            "scholarships": "Regents' and Chancellor's Scholarship, limited aid for non-residents",
            "website": "https://berkeley.edu"
        },
        "Carnegie Mellon University": {
            "city": "Pittsburgh, Pennsylvania", "type": "Private", "qs_rank": "#58",
            "tuition_usd": 64596, "tuition_display": "$64,596 / yr",
            "admission": "Strong STEM/CS portfolio, Test-optional, TOEFL 102+ / IELTS 7.5+",
            "scholarships": "Primarily domestic need-based aid; limited external scholarships for international",
            "website": "https://cmu.edu"
        },
        "Georgia Institute of Technology": {
            "city": "Atlanta, Georgia", "type": "Public", "qs_rank": "#114",
            "tuition_usd": 33794, "tuition_display": "$33,794 / yr (International)",
            "admission": "SAT/ACT required, strong math/science rigor, TOEFL 79+ / IELTS 6.5+",
            "scholarships": "Stamps President's Scholars, Graduate Research/Teaching Assistantships",
            "website": "https://gatech.edu"
        }
    },
    "United Kingdom": {
        "Imperial College London": {
            "city": "London", "type": "Public", "qs_rank": "#2",
            "tuition_usd": 51000, "tuition_display": "£39,100 – £43,300 / yr (~$51,000)",
            "admission": "A-Levels (A*A*A - AAA) or IB (38-42), IELTS 6.5–7.0, Admissions Tests",
            "scholarships": "President's Undergraduate Scholarships, Chevening (Master's), GREAT Scholarships",
            "website": "https://imperial.ac.uk"
        },
        "University of Oxford": {
            "city": "Oxford", "type": "Public", "qs_rank": "#4",
            "tuition_usd": 52000, "tuition_display": "£35,000 – £50,000 / yr (~$52,000)",
            "admission": "A-Levels (A*A*A - AAA), Subject Aptitude Test (MAT/PAT/TSA), Interview, IELTS 7.5",
            "scholarships": "Reach Oxford Scholarship, Rhodes Scholarship, Clarendon Fund",
            "website": "https://ox.ac.uk"
        },
        "University of Cambridge": {
            "city": "Cambridge", "type": "Public", "qs_rank": "#6",
            "tuition_usd": 49000, "tuition_display": "£32,000 – £45,000 / yr (~$49,000)",
            "admission": "A-Levels (A*A*A - A*AA), Written Assessment, Academic Interview, IELTS 7.5",
            "scholarships": "Cambridge Trust International Scholarships, Gates Cambridge (Postgrad)",
            "website": "https://cam.ac.uk"
        },
        "University College London (UCL)": {
            "city": "London", "type": "Public", "qs_rank": "#9",
            "tuition_usd": 42000, "tuition_display": "£29,000 – £38,000 / yr (~$42,000)",
            "admission": "A-Levels (A*AA - ABB) or IB (34-40), IELTS 6.5–7.5",
            "scholarships": "UCL Global Undergraduate Scholarship, Denys Holland Scholarship",
            "website": "https://ucl.ac.uk"
        },
        "University of Manchester": {
            "city": "Manchester", "type": "Public", "qs_rank": "#34",
            "tuition_usd": 36000, "tuition_display": "£25,000 – £33,000 / yr (~$36,000)",
            "admission": "A-Levels (AAA - ABB) or Foundation Year for FSc students, IELTS 6.0–7.0",
            "scholarships": "Global Futures Scholarship (£8,000/yr merit awards), Equity & Merit",
            "website": "https://manchester.ac.uk"
        }
    },
    "Germany": {
        "Technical University of Munich (TUM)": {
            "city": "Munich", "type": "Public", "qs_rank": "#28",
            "tuition_usd": 4300, "tuition_display": "€2,000 – €6,000 / yr (Non-EU fee introduced)",
            "admission": "A-Levels / 1 yr BSc in PK + Studienkolleg/VPD, IELTS 6.5 or German C1",
            "scholarships": "DAAD Scholarships, Deutschlandstipendium (€300/month), TUM Tuition Waivers",
            "website": "https://tum.de"
        },
        "RWTH Aachen University": {
            "city": "Aachen", "type": "Public", "qs_rank": "#99",
            "tuition_usd": 650, "tuition_display": "€0 Tuition (Only ~€300/semester student union fee)",
            "admission": "Direct entry with A-Levels or 1-yr university/Studienkolleg, German C1 or IELTS 6.5",
            "scholarships": "DAAD Scholarships, Deutschlandstipendium, RWTH Education Fund",
            "website": "https://rwth-aachen.de"
        },
        "Heidelberg University": {
            "city": "Heidelberg", "type": "Public", "qs_rank": "#84",
            "tuition_usd": 3300, "tuition_display": "€1,500 / semester (Baden-Württemberg Non-EU fee)",
            "admission": "University Entrance Qualification (HZB), DSH-2 / TestDaF or English B2/C1",
            "scholarships": "DAAD, Amirana Scholarship (for developing countries), Deutschlandstipendium",
            "website": "https://uni-heidelberg.de"
        },
        "Technical University of Berlin": {
            "city": "Berlin", "type": "Public", "qs_rank": "#147",
            "tuition_usd": 650, "tuition_display": "€0 Tuition (Only ~€310/semester transit & admin fee)",
            "admission": "Uni-Assist VPD evaluation, German C1 (BSc) or IELTS 6.5 (English MSc)",
            "scholarships": "DAAD, Deutschlandstipendium, Berlin Equal Opportunity Program",
            "website": "https://tu.berlin"
        }
    },
    "Canada": {
        "University of Toronto": {
            "city": "Toronto", "type": "Public", "qs_rank": "#25",
            "tuition_usd": 45000, "tuition_display": "CAD $60,000 – $65,000 / yr (~$45,000 USD)",
            "admission": "High school grades (85–95%+), Supplementary App, IELTS 6.5+ (no band <6.0)",
            "scholarships": "Lester B. Pearson International Scholarship (Full Ride), U of T Scholars",
            "website": "https://utoronto.ca"
        },
        "University of British Columbia (UBC)": {
            "city": "Vancouver", "type": "Public", "qs_rank": "#38",
            "tuition_usd": 35000, "tuition_display": "CAD $46,000 – $52,000 / yr (~$35,000 USD)",
            "admission": "Strong academic average + Personal Profile essays, IELTS 6.5+",
            "scholarships": "International Major Entrance Scholarship (IMES), Karen McKellin Award",
            "website": "https://ubc.ca"
        },
        "University of Waterloo": {
            "city": "Waterloo", "type": "Public", "qs_rank": "#115",
            "tuition_usd": 39000, "tuition_display": "CAD $50,000 – $68,000 / yr (Paid Co-op available)",
            "admission": "High grades + Admission Information Form (AIF) + Euclid Math Contest, IELTS 6.5",
            "scholarships": "President's Scholarship of Distinction, Co-op earnings ($10k–$20k/term)",
            "website": "https://uwaterloo.ca"
        }
    },
    "Australia": {
        "University of Melbourne": {
            "city": "Melbourne", "type": "Public", "qs_rank": "#13",
            "tuition_usd": 33000, "tuition_display": "AUD $45,000 – $54,000 / yr (~$33,000 USD)",
            "admission": "A-Levels / IB / FSc (80–90%+), IELTS 6.5 (min 6.0 in each band)",
            "scholarships": "Melbourne International Undergraduate Scholarship (up to 100% fee remission)",
            "website": "https://unimelb.edu.au"
        },
        "University of New South Wales (UNSW)": {
            "city": "Sydney", "type": "Public", "qs_rank": "#19",
            "tuition_usd": 32000, "tuition_display": "AUD $44,000 – $52,000 / yr (~$32,000 USD)",
            "admission": "A-Levels / IB / FSc (80%+), IELTS 6.5+",
            "scholarships": "UNSW International Scientia Coursework Scholarship (Full or $20k/yr)",
            "website": "https://unsw.edu.au"
        }
    },
    "Malaysia": {
        "University of Malaya (UM)": {
            "city": "Kuala Lumpur", "type": "Public", "qs_rank": "#60",
            "tuition_usd": 4200, "tuition_display": "$3,500 – $5,000 / yr",
            "admission": "A-Levels / FSc (min 80%), IELTS 5.5–6.0",
            "scholarships": "Malaysian International Scholarship (MIS), UM Excellence Scholarship",
            "website": "https://um.edu.my"
        },
        "Monash University Malaysia": {
            "city": "Bandar Sunway", "type": "Private", "qs_rank": "#37 (Monash Global)",
            "tuition_usd": 10500, "tuition_display": "$9,500 – $12,000 / yr (Australian degree)",
            "admission": "A-Levels / FSc (min 75–80%), IELTS 6.5",
            "scholarships": "Monash High Achiever Award (RM 10,000/yr tuition fee waiver)",
            "website": "https://monash.edu.my"
        }
    },
    "Turkey": {
        "Middle East Technical University (METU)": {
            "city": "Ankara", "type": "Public", "qs_rank": "#285",
            "tuition_usd": 1500, "tuition_display": "$1,000 – $2,000 / yr (English-medium)",
            "admission": "SAT (min 1200–1350+) or TR-YÖS exam, High School Diploma",
            "scholarships": "Türkiye Bursları (Full-ride gov scholarship), METU Merit Fee Waivers",
            "website": "https://metu.edu.tr"
        },
        "Koç University": {
            "city": "Istanbul", "type": "Private", "qs_rank": "#401",
            "tuition_usd": 19500, "tuition_display": "$19,500 / yr (Medicine higher)",
            "admission": "SAT / IB / A-Levels + Motivation Letter + Interview, TOEFL 80+",
            "scholarships": "Koç University Merit Scholarships (25% to 100% tuition waivers), Türkiye Bursları",
            "website": "https://ku.edu.tr"
        }
    },
    "China": {
        "Tsinghua University": {
            "city": "Beijing", "type": "Public", "qs_rank": "#20",
            "tuition_usd": 4200, "tuition_display": "RMB 26,000 – 40,000 / yr (~$4,200 USD)",
            "admission": "High school transcripts, SAT/A-Levels, HSK 5 (or IELTS for English programs)",
            "scholarships": "Chinese Government Scholarship (CSC - Full Ride), Beijing Gov Scholarship",
            "website": "https://tsinghua.edu.cn"
        },
        "Zhejiang University": {
            "city": "Hangzhou", "type": "Public", "qs_rank": "#47",
            "tuition_usd": 3500, "tuition_display": "RMB 20,000 – 30,000 / yr (~$3,500 USD)",
            "admission": "High school diploma, Strong GPA, English or HSK proficiency",
            "scholarships": "CSC Full Scholarship, Zhejiang University Presidential Scholarship",
            "website": "https://zju.edu.cn"
        }
    },
    "United Arab Emirates": {
        "Khalifa University": {
            "city": "Abu Dhabi", "type": "Public", "qs_rank": "#202",
            "tuition_usd": 13600, "tuition_display": "AED 50,000 / yr (~$13,600 USD)",
            "admission": "High school min 85–90%, EmSAT / SAT Math, IELTS 6.0+",
            "scholarships": "Full-ride merit scholarships (100% tuition + stipend for top international students)",
            "website": "https://ku.ac.ae"
        },
        "American University of Sharjah (AUS)": {
            "city": "Sharjah", "type": "Private", "qs_rank": "#332",
            "tuition_usd": 27000, "tuition_display": "AED 99,000 / yr (~$27,000 USD)",
            "admission": "High school min 80%, IELTS 6.5 / TOEFL 80",
            "scholarships": "Chancellor's Scholars Award, Merit & Financial Grants (20%–50% off)",
            "website": "https://aus.edu"
        }
    },
    "Saudi Arabia": {
        "King Fahd University of Petroleum & Minerals (KFUPM)": {
            "city": "Dhahran", "type": "Public", "qs_rank": "#101",
            "tuition_usd": 0, "tuition_display": "Free / Fully Funded for admitted international students",
            "admission": "SAT Math (700+), High school min 90%+, TOEFL/IELTS",
            "scholarships": "Full Scholarship (Tuition, housing, monthly stipend, medical, airfare)",
            "website": "https://kfupm.edu.sa"
        },
        "King Saud University": {
            "city": "Riyadh", "type": "Public", "qs_rank": "#200",
            "tuition_usd": 0, "tuition_display": "Free / Fully Funded via Saudi Study Platform",
            "admission": "High school min 85%+, GAT / SAAT or SAT equivalents",
            "scholarships": "Saudi Government External Scholarship (Tuition + monthly stipend + housing)",
            "website": "https://ksu.edu.sa"
        }
    }
}

# =====================================================
# UNIVERSITY CARD COMPONENT
# =====================================================
def show_university_details(name, info, country, degree, level):
    col1, col2, col3 = st.columns(3)
    col1.metric("QS World Rank", info["qs_rank"])
    col2.metric("Institution Type", info["type"])
    col3.metric("Est. Annual Tuition", info["tuition_display"].split("(")[0].strip())

    st.write(f"**📍 Location:** {info['city']}, {country}")
    st.write(f"**🎓 Exploring:** {level} in {degree}")

    st.markdown("#### 💰 Tuition & Costs")
    st.info(f"**Estimated Tuition:** {info['tuition_display']} *(Varies by exact programme & nationality)*")

    st.markdown("#### 📝 Admission Requirements")
    st.write(info["admission"])

    st.markdown("#### 🏅 Available Scholarships")
    st.success(info["scholarships"])

    btn_col1, btn_col2 = st.columns([1, 2])
    with btn_col1:
        st.link_button("🌐 Official Website", info["website"], use_container_width=True)
    with btn_col2:
        is_saved = name in st.session_state.shortlist
        label = "❌ Remove from Shortlist" if is_saved else "⭐ Save to Shortlist"
        if st.button(label, key=f"btn_{name}", use_container_width=True):
            if is_saved:
                st.session_state.shortlist.remove(name)
            else:
                st.session_state.shortlist.append(name)
            st.rerun()

# =====================================================
# PAGE 1: HOME
# =====================================================
if page == "Home":
    st.markdown("""
    <section class="df-hero">
        <div class="df-eyebrow">Your academic journey, thoughtfully guided</div>
        <h1>Find the degree that<br>fits your future.</h1>
        <p>Explore study paths, discover universities around the world, compare your options,
        and plan your next step with more confidence.</p>
        <span class="df-pill">✦ Explore · Compare · Plan</span>
    </section>
    """, unsafe_allow_html=True)

    st.markdown("### Welcome to DegreeFinder")
    st.markdown(
        '<p class="df-section-note">A smarter space to explore degrees, universities and your admission goals.</p>',
        unsafe_allow_html=True
    )

    m1, m2, m3, m4 = st.columns(4)
    total_unis = sum(len(u) for u in universities.values())
    total_degrees = sum(len(d) for d in degree_fields.values())
    m1.metric("Countries Covered", len(universities))
    m2.metric("Universities Listed", total_unis)
    m3.metric("Degree Programmes", total_degrees)
    m4.metric("Interactive Tools", "4 Modules")

    st.divider()

    col_left, col_right = st.columns(2)
    with col_left:
        st.markdown("### 🌍 Countries Included")
        for c, unis in universities.items():
            st.write(f"• **{c}** ({len(unis)} institutions)")

    with col_right:
        st.markdown("### 📚 Academic Fields")
        for field, degs in degree_fields.items():
            st.write(f"• **{field}** ({len(degs)} degrees)")

# =====================================================
# PAGE 2: DEGREE RECOMMENDATIONS
# =====================================================
elif page == "Degree Recommendations":
    st.title("🎯 Degree Recommendation System")
    st.write("Tell us about your academic background and interests to find your best-fit degrees.")

    with st.form("recommendation_form"):
        c1, c2 = st.columns(2)
        with c1:
            name = st.text_input("Your Name (Optional)", placeholder="e.g., Ali")
        with c2:
            group = st.selectbox(
                "Intermediate / High School Track",
                ["Pre-Engineering", "Pre-Medical", "ICS", "I.Com", "FA / Humanities", "A-Levels / IB / Other"]
            )

        subjects = st.multiselect(
            "Which subjects do you enjoy?",
            [
                "Mathematics", "Physics", "Chemistry", "Biology",
                "Computer Science", "Statistics", "Business Studies",
                "Economics", "Psychology", "English", "Fine Arts"
            ]
        )

        interests = st.multiselect(
            "What are your core interests?",
            [
                "Technology", "Programming", "Research", "Helping People",
                "Business", "Management", "Creativity", "Problem Solving",
                "Science", "Communication", "Design", "Environment"
            ]
        )

        strengths = st.multiselect(
            "What are your top strengths?",
            [
                "Mathematics", "Physics", "Chemistry", "Biology",
                "Computer Science", "Communication", "Creativity",
                "Business", "Analytical Thinking"
            ]
        )

        careers = st.multiselect(
            "Which career industries appeal to you?",
            [
                "Technology", "Healthcare", "Research", "Business",
                "Education", "Engineering", "Creative Industries",
                "Law", "Agriculture", "Finance"
            ]
        )

        submitted = st.form_submit_button("🔍 Find My Degree Recommendations", use_container_width=True)

    if submitted:
        if not subjects or not interests or not strengths or not careers:
            st.warning("Please select at least one option in Subjects, Interests, Strengths, and Career Industries.")
        else:
            degree_profiles = {
                "Computer Science": {
                    "field": "Computing and Technology",
                    "groups": ["ICS", "Pre-Engineering", "A-Levels / IB / Other"],
                    "subjects": ["Mathematics", "Computer Science"],
                    "interests": ["Technology", "Programming", "Problem Solving"],
                    "strengths": ["Mathematics", "Computer Science", "Analytical Thinking"],
                    "careers": ["Technology", "Research"]
                },
                "Data Science": {
                    "field": "Computing and Technology",
                    "groups": ["ICS", "Pre-Engineering", "A-Levels / IB / Other"],
                    "subjects": ["Mathematics", "Computer Science", "Statistics"],
                    "interests": ["Technology", "Research", "Problem Solving"],
                    "strengths": ["Mathematics", "Computer Science", "Analytical Thinking"],
                    "careers": ["Technology", "Research", "Finance"]
                },
                "Artificial Intelligence": {
                    "field": "Computing and Technology",
                    "groups": ["ICS", "Pre-Engineering", "A-Levels / IB / Other"],
                    "subjects": ["Mathematics", "Computer Science", "Physics"],
                    "interests": ["Technology", "Programming", "Research"],
                    "strengths": ["Mathematics", "Computer Science", "Analytical Thinking"],
                    "careers": ["Technology", "Research"]
                },
                "Software Engineering": {
                    "field": "Computing and Technology",
                    "groups": ["ICS", "Pre-Engineering", "A-Levels / IB / Other"],
                    "subjects": ["Mathematics", "Computer Science"],
                    "interests": ["Technology", "Programming", "Creativity"],
                    "strengths": ["Mathematics", "Computer Science"],
                    "careers": ["Technology"]
                },
                "Cyber Security": {
                    "field": "Computing and Technology",
                    "groups": ["ICS", "Pre-Engineering", "A-Levels / IB / Other"],
                    "subjects": ["Computer Science", "Mathematics"],
                    "interests": ["Technology", "Problem Solving"],
                    "strengths": ["Computer Science", "Analytical Thinking"],
                    "careers": ["Technology"]
                },
                "Electrical Engineering": {
                    "field": "Engineering",
                    "groups": ["Pre-Engineering", "ICS", "A-Levels / IB / Other"],
                    "subjects": ["Physics", "Mathematics"],
                    "interests": ["Technology", "Problem Solving"],
                    "strengths": ["Physics", "Mathematics"],
                    "careers": ["Engineering", "Technology"]
                },
                "Mechanical Engineering": {
                    "field": "Engineering",
                    "groups": ["Pre-Engineering", "A-Levels / IB / Other"],
                    "subjects": ["Physics", "Mathematics"],
                    "interests": ["Problem Solving", "Design"],
                    "strengths": ["Physics", "Mathematics"],
                    "careers": ["Engineering"]
                },
                "Biomedical Engineering": {
                    "field": "Engineering",
                    "groups": ["Pre-Engineering", "Pre-Medical", "A-Levels / IB / Other"],
                    "subjects": ["Biology", "Physics", "Mathematics"],
                    "interests": ["Technology", "Helping People", "Research"],
                    "strengths": ["Biology", "Physics", "Mathematics"],
                    "careers": ["Engineering", "Healthcare", "Research"]
                },
                "Medicine (MBBS/MD)": {
                    "field": "Medical and Health Sciences",
                    "groups": ["Pre-Medical", "A-Levels / IB / Other"],
                    "subjects": ["Biology", "Chemistry"],
                    "interests": ["Helping People", "Science"],
                    "strengths": ["Biology", "Chemistry"],
                    "careers": ["Healthcare"]
                },
                "Pharmacy": {
                    "field": "Medical and Health Sciences",
                    "groups": ["Pre-Medical", "A-Levels / IB / Other"],
                    "subjects": ["Chemistry", "Biology"],
                    "interests": ["Science", "Helping People", "Research"],
                    "strengths": ["Chemistry", "Biology"],
                    "careers": ["Healthcare", "Research"]
                },
                "Doctor of Physical Therapy": {
                    "field": "Medical and Health Sciences",
                    "groups": ["Pre-Medical", "A-Levels / IB / Other"],
                    "subjects": ["Biology", "Chemistry"],
                    "interests": ["Helping People", "Science"],
                    "strengths": ["Biology", "Communication"],
                    "careers": ["Healthcare"]
                },
                "Biotechnology": {
                    "field": "Natural Sciences",
                    "groups": ["Pre-Medical", "A-Levels / IB / Other"],
                    "subjects": ["Biology", "Chemistry"],
                    "interests": ["Research", "Science", "Environment"],
                    "strengths": ["Biology", "Chemistry"],
                    "careers": ["Healthcare", "Research", "Agriculture"]
                },
                "Environmental Science": {
                    "field": "Natural Sciences",
                    "groups": ["Pre-Medical", "Pre-Engineering", "FA / Humanities", "A-Levels / IB / Other"],
                    "subjects": ["Biology", "Chemistry"],
                    "interests": ["Environment", "Science", "Research"],
                    "strengths": ["Biology", "Analytical Thinking"],
                    "careers": ["Agriculture", "Research"]
                },
                "Business Administration": {
                    "field": "Business and Management",
                    "groups": ["I.Com", "ICS", "Pre-Engineering", "FA / Humanities", "A-Levels / IB / Other"],
                    "subjects": ["Business Studies", "Economics", "Mathematics"],
                    "interests": ["Business", "Management", "Communication"],
                    "strengths": ["Business", "Communication"],
                    "careers": ["Business", "Finance"]
                },
                "Accounting and Finance": {
                    "field": "Business and Management",
                    "groups": ["I.Com", "ICS", "Pre-Engineering", "A-Levels / IB / Other"],
                    "subjects": ["Business Studies", "Economics", "Mathematics", "Statistics"],
                    "interests": ["Business", "Problem Solving"],
                    "strengths": ["Mathematics", "Business", "Analytical Thinking"],
                    "careers": ["Finance", "Business"]
                },
                "Economics": {
                    "field": "Social Sciences",
                    "groups": ["ICS", "I.Com", "FA / Humanities", "Pre-Engineering", "A-Levels / IB / Other"],
                    "subjects": ["Economics", "Mathematics", "Statistics"],
                    "interests": ["Research", "Problem Solving", "Business"],
                    "strengths": ["Mathematics", "Analytical Thinking", "Business"],
                    "careers": ["Finance", "Business", "Research"]
                },
                "Psychology": {
                    "field": "Social Sciences",
                    "groups": ["Pre-Medical", "ICS", "FA / Humanities", "I.Com", "A-Levels / IB / Other"],
                    "subjects": ["Psychology", "Biology"],
                    "interests": ["Helping People", "Research", "Communication"],
                    "strengths": ["Communication", "Biology"],
                    "careers": ["Healthcare", "Education", "Research"]
                },
                "Law": {
                    "field": "Law and Education",
                    "groups": ["FA / Humanities", "I.Com", "ICS", "Pre-Engineering", "Pre-Medical", "A-Levels / IB / Other"],
                    "subjects": ["English"],
                    "interests": ["Communication", "Research", "Helping People"],
                    "strengths": ["Communication", "Analytical Thinking"],
                    "careers": ["Law"]
                },
                "Architecture": {
                    "field": "Architecture and Agriculture",
                    "groups": ["Pre-Engineering", "ICS", "FA / Humanities", "A-Levels / IB / Other"],
                    "subjects": ["Mathematics", "Physics", "Fine Arts"],
                    "interests": ["Creativity", "Design"],
                    "strengths": ["Creativity", "Mathematics"],
                    "careers": ["Creative Industries", "Engineering"]
                },
                "Graphic Design": {
                    "field": "Arts and Humanities",
                    "groups": ["FA / Humanities", "ICS", "I.Com", "A-Levels / IB / Other"],
                    "subjects": ["Fine Arts", "Computer Science"],
                    "interests": ["Creativity", "Design", "Communication"],
                    "strengths": ["Creativity"],
                    "careers": ["Creative Industries"]
                }
            }

            results = []

            for degree_name, details in degree_profiles.items():
                score = 0
                max_score = (
                    20 +
                    len(details["subjects"]) * 10 +
                    len(details["interests"]) * 8 +
                    len(details["strengths"]) * 8 +
                    len(details["careers"]) * 10
                )

                matched_reasons = []

                if group in details["groups"]:
                    score += 20
                    matched_reasons.append(f"Track ({group})")

                sub_matches = list(set(subjects) & set(details["subjects"]))
                score += len(sub_matches) * 10
                matched_reasons.extend(sub_matches)

                int_matches = list(set(interests) & set(details["interests"]))
                score += len(int_matches) * 8
                matched_reasons.extend(int_matches)

                str_matches = list(set(strengths) & set(details["strengths"]))
                score += len(str_matches) * 8

                car_matches = list(set(careers) & set(details["careers"]))
                score += len(car_matches) * 10
                matched_reasons.extend(car_matches)

                percentage = round((score / max_score) * 100)
                results.append((degree_name, percentage, details["field"], list(dict.fromkeys(matched_reasons))))

            st.session_state.rec_results = sorted(results, key=lambda item: item[1], reverse=True)
            st.session_state.rec_name = name.strip()

    if "rec_results" in st.session_state:
        st.divider()
        greeting = f"for {st.session_state.rec_name}" if st.session_state.rec_name else ""
        st.header(f"🏆 Top Degree Recommendations {greeting}")

        for index, (degree_name, pct, field_name, reasons) in enumerate(st.session_state.rec_results[:5], start=1):
            with st.container(border=True):
                top_col1, top_col2 = st.columns([3, 1])
                top_col1.subheader(f"{index}. {degree_name}")
                top_col2.metric("Match Score", f"{pct}%")

                st.progress(min(pct / 100, 1.0))
                st.write(f"**Academic Field:** {field_name}")
                if reasons:
                    st.write("**Matched on:** " + ", ".join(reasons))

                if st.button(f"🌍 Explore Universities for {degree_name}", key=f"explore_{degree_name}"):
                    st.session_state.selected_field = field_name
                    st.session_state.selected_degree = degree_name
                    st.session_state.nav_page = "University Explorer"
                    st.rerun()

        st.caption(
            "Disclaimer: Match percentages reflect alignment with your stated interests and academic track. "
            "Always verify specific entry test and subject prerequisites with your target university."
        )

# =====================================================
# PAGE 3: DEGREE VS. DEGREE COMPARATOR
# =====================================================
elif page == "Degree vs. Degree":
    st.title("⚔️ Degree vs. Degree Comparator")
    st.write("Torn between two degrees? Compare their math load, coding/lab intensity, core courses, and career paths side by side.")

    available_degrees = list(degree_comparison_data.keys())

    sel_col1, sel_col2 = st.columns(2)
    with sel_col1:
        deg_a = st.selectbox("Select First Degree", available_degrees, index=0)
    with sel_col2:
        deg_b = st.selectbox("Select Second Degree", available_degrees, index=1)

    if deg_a == deg_b:
        st.warning("Select two different degrees above to compare them side by side.")
    else:
        info_a = degree_comparison_data[deg_a]
        info_b = degree_comparison_data[deg_b]

        st.divider()
        col_a, col_b = st.columns(2, border=True)

        with col_a:
            st.header(f"📘 {deg_a}")
            st.caption(f"{info_a['field']} • {info_a['duration']}")
            st.write(f"**Focus Style:** {info_a['theory_vs_applied']}")

            st.write(f"**Math Intensity:** {info_a['math_level']}%")
            st.progress(info_a["math_level"] / 100)

            st.write(f"**Coding / Lab Workload:** {info_a['coding_lab_level']}%")
            st.progress(info_a["coding_lab_level"] / 100)

            st.markdown("#### 📚 Core Subjects")
            for subj in info_a["core_subjects"]:
                st.write(f"• {subj}")

            st.markdown("#### 💼 Common Career Roles")
            for role in info_a["career_roles"]:
                st.write(f"• {role}")

            st.info(f"**Best For:** {info_a['best_for']}")

            if st.button(f"🌍 Find Universities for {deg_a}", key="cmp_btn_a", use_container_width=True):
                st.session_state.selected_field = info_a["field"]
                st.session_state.selected_degree = deg_a
                st.session_state.nav_page = "University Explorer"
                st.rerun()

        with col_b:
            st.header(f"📙 {deg_b}")
            st.caption(f"{info_b['field']} • {info_b['duration']}")
            st.write(f"**Focus Style:** {info_b['theory_vs_applied']}")

            st.write(f"**Math Intensity:** {info_b['math_level']}%")
            st.progress(info_b["math_level"] / 100)

            st.write(f"**Coding / Lab Workload:** {info_b['coding_lab_level']}%")
            st.progress(info_b["coding_lab_level"] / 100)

            st.markdown("#### 📚 Core Subjects")
            for subj in info_b["core_subjects"]:
                st.write(f"• {subj}")

            st.markdown("#### 💼 Common Career Roles")
            for role in info_b["career_roles"]:
                st.write(f"• {role}")

            st.info(f"**Best For:** {info_b['best_for']}")

            if st.button(f"🌍 Find Universities for {deg_b}", key="cmp_btn_b", use_container_width=True):
                st.session_state.selected_field = info_b["field"]
                st.session_state.selected_degree = deg_b
                st.session_state.nav_page = "University Explorer"
                st.rerun()

# =====================================================
# PAGE 4: UNIVERSITY EXPLORER
# =====================================================
elif page == "University Explorer":
    st.title("🌍 University Explorer")
    st.write("Filter universities by country, budget, institution type, and compare them side by side.")

    field_keys = list(degree_fields.keys())
    default_field_idx = field_keys.index(st.session_state.selected_field) if st.session_state.selected_field in field_keys else 0

    f1, f2, f3, f4 = st.columns(4)
    with f1:
        country = st.selectbox("Select Country", list(universities.keys()))
    with f2:
        level = st.selectbox("Study Level", ["Bachelor's", "Master's"])
    with f3:
        field = st.selectbox("Academic Field", field_keys, index=default_field_idx)
        st.session_state.selected_field = field
    with f4:
        deg_list = degree_fields[field]
        default_deg_idx = deg_list.index(st.session_state.selected_degree) if st.session_state.selected_degree in deg_list else 0
        degree = st.selectbox("Degree Programme", deg_list, index=default_deg_idx)
        st.session_state.selected_degree = degree

    s1, s2, s3 = st.columns([2, 1, 1])
    with s1:
        search_query = st.text_input("🔍 Search by university name or city", placeholder="e.g., Lahore, Munich, MIT...")
    with s2:
        inst_type = st.selectbox("Institution Type", ["All", "Public", "Private"])
    with s3:
        max_budget = st.number_input("Max Annual Tuition (USD)", min_value=0, max_value=100000, value=70000, step=1000)

    st.divider()

    university_list = universities[country]

    filtered_unis = {}
    for name, info in university_list.items():
        matches_search = (
            search_query.lower() in name.lower() or
            search_query.lower() in info["city"].lower()
        )
        matches_type = (inst_type == "All") or (info["type"] == inst_type)
        matches_budget = info["tuition_usd"] <= max_budget

        if matches_search and matches_type and matches_budget:
            filtered_unis[name] = info

    st.subheader(f"Universities in {country} ({len(filtered_unis)} found)")
    st.caption(f"Exploring **{level} in {degree}** • Verify exact programme availability on each university's official site.")

    if not filtered_unis:
        st.warning("No universities match your current search or budget filters. Try increasing the max tuition or clearing the search bar.")
    else:
        selected_universities = st.multiselect(
            "⚖️ Select up to 3 universities to compare side by side",
            list(filtered_unis.keys()),
            max_selections=3
        )

        if selected_universities:
            st.markdown("### ⚖️ Side-by-Side Comparison")
            comparison_data = []
            for name in selected_universities:
                info = filtered_unis[name]
                comparison_data.append({
                    "University": name,
                    "City": info["city"],
                    "Type": info["type"],
                    "QS Rank": info["qs_rank"],
                    "Est. Tuition": info["tuition_display"],
                    "Admission Requirements": info["admission"],
                    "Scholarships": info["scholarships"]
                })

            st.dataframe(comparison_data, use_container_width=True, hide_index=True)
            st.divider()

        st.markdown("### 🏛️ University Profiles")
        for index, (name, info) in enumerate(filtered_unis.items(), start=1):
            badge = "⭐ " if name in st.session_state.shortlist else ""
            with st.expander(f"{index}. {badge}{name} — {info['city']} (QS: {info['qs_rank']})"):
                show_university_details(name, info, country, degree, level)

# =====================================================
# PAGE 5: MERIT CALCULATOR & TARGET SIMULATOR
# =====================================================
elif page == "Merit Calculator":
    st.title("🧮 Merit Calculator & What-If Target Simulator")
    st.write("Calculate your current admission aggregate or simulate the exact Entry Test score needed to hit your dream closing merit.")

    calc_mode = st.radio(
        "Choose Calculator Mode",
        ["📊 Standard Aggregate Calculator", "🎯 What-If Entry Test Target Simulator"],
        horizontal=True
    )

    formula_presets = {
        "NUST (NET 75% | FSc/A-Levels 15% | Matric/O-Levels 10%)": (0.10, 0.15, 0.75, 200),
        "UET Lahore (ECAT 33% | FSc Part-I 50% | Matric 17%)": (0.17, 0.50, 0.33, 400),
        "FAST-NUCES (NU Test 50% | FSc/ICS 40% | Matric 10%)": (0.10, 0.40, 0.50, 100),
        "COMSATS (NTS NAT 50% | FSc/ICS 40% | Matric 10%)": (0.10, 0.40, 0.50, 100),
        "Medical / MDCAT (MDCAT 50% | FSc 40% | Matric 10%)": (0.10, 0.40, 0.50, 200),
        "Custom Weightage": None
    }

    selected_preset = st.selectbox("Select University / Formula Preset", list(formula_presets.keys()))

    if formula_presets[selected_preset] is not None:
        w_matric, w_fsc, w_test, default_test_max = formula_presets[selected_preset]
    else:
        st.markdown("#### Custom Weightages (Must total 100%)")
        wc1, wc2, wc3 = st.columns(3)
        w_matric = wc1.number_input("Matric / O-Levels %", 0, 100, 10) / 100
        w_fsc = wc2.number_input("FSc / ICS / A-Levels %", 0, 100, 40) / 100
        w_test = wc3.number_input("Entry Test %", 0, 100, 50) / 100
        default_test_max = 100

    st.divider()

    col_m, col_f, col_t = st.columns(3)

    with col_m:
        st.markdown("#### 1. Matric / O-Levels")
        m_obt = st.number_input("Obtained Marks", min_value=0.0, max_value=1200.0, value=980.0, key="m_obt")
        m_tot = st.number_input("Total Marks", min_value=1.0, max_value=1200.0, value=1100.0, key="m_tot")

    with col_f:
        st.markdown("#### 2. FSc / ICS / A-Levels")
        f_obt = st.number_input("Obtained Marks", min_value=0.0, max_value=1200.0, value=960.0, key="f_obt")
        f_tot = st.number_input("Total Marks", min_value=1.0, max_value=1200.0, value=1100.0, key="f_tot")

    if round(w_matric + w_fsc + w_test, 2) != 1.0:
        st.error(f"Weightages currently sum to {round((w_matric + w_fsc + w_test) * 100)}%. Please adjust them to total 100%.")
    elif m_obt > m_tot or f_obt > f_tot:
        st.error("Obtained marks cannot exceed total marks.")
    else:
        matric_pct = (m_obt / m_tot) * 100
        fsc_pct = (f_obt / f_tot) * 100

        # MODE 1: STANDARD AGGREGATE CALCULATOR
        if calc_mode == "📊 Standard Aggregate Calculator":
            with col_t:
                st.markdown("#### 3. Entry Test")
                t_obt = st.number_input("Test Score Obtained", min_value=0.0, max_value=1600.0, value=float(int(default_test_max * 0.75)), key="t_obt")
                t_tot = st.number_input("Test Total Marks", min_value=1.0, max_value=1600.0, value=float(default_test_max), key="t_tot")

            if t_obt > t_tot:
                st.error("Test score obtained cannot exceed total test marks.")
            else:
                test_pct = (t_obt / t_tot) * 100
                aggregate = (matric_pct * w_matric) + (fsc_pct * w_fsc) + (test_pct * w_test)

                st.divider()
                r1, r2, r3, r4 = st.columns(4)
                r1.metric("Matric / O-Levels", f"{matric_pct:.2f}%")
                r2.metric("FSc / A-Levels", f"{fsc_pct:.2f}%")
                r3.metric("Entry Test", f"{test_pct:.2f}%")
                r4.metric("Final Aggregate", f"{aggregate:.2f}%")

                st.progress(min(aggregate / 100, 1.0))

                if aggregate >= 80:
                    st.success("🌟 **Highly Competitive Aggregate (80%+):** Strong chance for top-tier computing, engineering, and medical seats.")
                elif aggregate >= 70:
                    st.info("✅ **Solid Aggregate (70%–79.9%):** Competitive for most engineering, business, and computing programmes.")
                elif aggregate >= 60:
                    st.warning("⚠️ **Moderate Aggregate (60%–69.9%):** Eligible for general admissions; consider applying across multiple campuses or programmes.")
                else:
                    st.error("📌 **Below 60%:** Check minimum eligibility thresholds (many engineering/computing programmes require at least 60% in FSc/ICS).")

        # MODE 2: WHAT-IF ENTRY TEST TARGET SIMULATOR
        else:
            with col_t:
                st.markdown("#### 3. Target Goal")
                target_agg = st.number_input("Target Closing Aggregate (%)", min_value=40.0, max_value=99.0, value=79.5, step=0.5)
                sim_test_max = st.number_input("Entry Test Total Marks", min_value=1.0, max_value=1600.0, value=float(default_test_max), key="sim_t_tot")

            st.divider()
            academic_contribution = (matric_pct * w_matric) + (fsc_pct * w_fsc)

            if w_test == 0:
                st.warning("Entry test weightage is set to 0%.")
            else:
                required_test_pct = (target_agg - academic_contribution) / w_test
                required_test_marks = (required_test_pct / 100) * sim_test_max

                m1, m2, m3 = st.columns(3)
                m1.metric("Academic Contribution", f"{academic_contribution:.2f}%", help="Points already secured from Matric + FSc")
                m2.metric("Required Test %", f"{max(0.0, required_test_pct):.2f}%")
                m3.metric("Required Test Score", f"{max(0.0, required_test_marks):.1f} / {int(sim_test_max)}")

                if required_test_pct > 100:
                    st.error(
                        f"🚫 **Mathematically Unreachable:** Even scoring {int(sim_test_max)}/{int(sim_test_max)} (100%) on the entry test "
                        f"gives a maximum possible aggregate of **{academic_contribution + (w_test * 100):.2f}%**. "
                        "Try lowering the target aggregate or selecting a university with higher Entry Test weightage (like NUST's 75%)."
                    )
                elif required_test_pct <= 0:
                    st.success("🎉 **Target Already Secured!** Your Matric and FSc marks alone exceed your target aggregate.")
                else:
                    st.progress(min(required_test_pct / 100, 1.0))
                    if required_test_pct >= 85:
                        st.warning(f"🔥 **High Target:** You need at least **{required_test_marks:.0f} out of {int(sim_test_max)}** ({required_test_pct:.1f}%). Focus heavily on past papers and time management.")
                    elif required_test_pct >= 65:
                        st.info(f"🎯 **Achievable Goal:** Aim for **{required_test_marks:.0f}+ out of {int(sim_test_max)}** ({required_test_pct:.1f}%) to hit your {target_agg}% target.")
                    else:
                        st.success(f"✅ **Comfortable Target:** Scoring **{required_test_marks:.0f} out of {int(sim_test_max)}** ({required_test_pct:.1f}%) is enough to reach {target_agg}%.")
   

# =====================================================
# PAGE 6: ADMISSION PREDICTOR
# =====================================================
elif page == "Admission Predictor":
    st.title("🎓 Where Can I Get Admission?")
    st.write("Estimate your aggregate, then compare it with previous closing merits for the programmes you are considering.")
    st.info("Use the current admission prospectus for the exact merit formula. Closing merits change each year and are not admission guarantees.")

    st.markdown("### 1. Enter your academic marks")
    a1, a2, a3 = st.columns(3)
    with a1:
        ap_m_obt = st.number_input("Matric obtained marks", min_value=0.0, value=1050.0, max_value=1200.0, key="ap_m_obt")
        ap_m_tot = st.number_input("Matric total marks", min_value=1.0, value=1200.0, max_value=1200.0, key="ap_m_tot")
    with a2:
        ap_i_obt = st.number_input("Intermediate obtained marks", min_value=0.0, value=1050.0, max_value=1200.0, key="ap_i_obt")
        ap_i_tot = st.number_input("Intermediate total marks", min_value=1.0, value=1200.0, max_value=1200.0, key="ap_i_tot")
    with a3:
        ap_test_obt = st.number_input("Entry test obtained marks", min_value=0.0, value=280.0, max_value=1000.0, key="ap_test_obt")
        ap_test_tot = st.number_input("Entry test total marks", min_value=1.0, value=400.0, max_value=1000.0, key="ap_test_tot")

    st.markdown("### 2. Select the university's merit formula")
    ap_formula = st.selectbox("Formula", ["UET-style example (verify current prospectus)", "NUST-style example (verify current prospectus)", "Equal custom formula", "Enter my own weightages"])
    if ap_formula == "UET-style example (verify current prospectus)":
        ap_wm, ap_wi, ap_wt = 0.17, 0.50, 0.33
        st.caption("Example weights: Matric 17%, Intermediate 50%, Entry test 33%. Confirm the current programme/category policy before relying on this.")
    elif ap_formula == "NUST-style example (verify current prospectus)":
        ap_wm, ap_wi, ap_wt = 0.10, 0.15, 0.75
        st.caption("Example weights: Matric 10%, Intermediate 15%, Entry test 75%. Confirm the current policy and accepted qualification equivalence.")
    elif ap_formula == "Equal custom formula":
        ap_wm, ap_wi, ap_wt = 1/3, 1/3, 1/3
        st.caption("This is only a mathematical example, not an official university formula.")
    else:
        aw1, aw2, aw3 = st.columns(3)
        ap_wm = aw1.number_input("Matric weight (%)", 0, 100, 10, key="ap_wm") / 100
        ap_wi = aw2.number_input("Intermediate weight (%)", 0, 100, 40, key="ap_wi") / 100
        ap_wt = aw3.number_input("Entry-test weight (%)", 0, 100, 50, key="ap_wt") / 100

    weights_valid = abs((ap_wm + ap_wi + ap_wt) - 1.0) < 0.0001
    marks_valid = ap_m_obt <= ap_m_tot and ap_i_obt <= ap_i_tot and ap_test_obt <= ap_test_tot
    if not weights_valid:
        st.error("The three weightages must add up to 100%.")
    elif not marks_valid:
        st.error("Obtained marks cannot be greater than total marks.")
    else:
        ap_m_pct = ap_m_obt / ap_m_tot * 100
        ap_i_pct = ap_i_obt / ap_i_tot * 100
        ap_t_pct = ap_test_obt / ap_test_tot * 100
        ap_aggregate = ap_m_pct * ap_wm + ap_i_pct * ap_wi + ap_t_pct * ap_wt
        st.markdown("### Your estimated aggregate")
        k1, k2, k3, k4 = st.columns(4)
        k1.metric("Matric %", f"{ap_m_pct:.2f}%")
        k2.metric("Intermediate %", f"{ap_i_pct:.2f}%")
        k3.metric("Entry test %", f"{ap_t_pct:.2f}%")
        k4.metric("Aggregate", f"{ap_aggregate:.2f}%")
        st.progress(min(ap_aggregate / 100, 1.0))

        st.markdown("### 3. Compare programmes with previous closing merit")
        st.write("Enter closing merits from an official previous merit list. Add one programme per line using: Programme name, closing merit")
        closing_text = st.text_area(
            "Previous closing merits (%)",
            value="Computer Science, 90.00\nData Science, 87.50\nSoftware Engineering, 85.00\nElectrical Engineering, 82.00",
            height=130,
            help="The prefilled numbers are demonstration examples only. Replace them with figures from the official university merit list."
        )
        st.warning("The sample closing-merit values above are illustrative only. Do not treat them as actual current or historical university cut-offs.")
        if st.button("Compare my aggregate", type="primary", key="run_admission_predictor"):
            comparisons = []
            invalid_lines = []
            for line_no, line in enumerate(closing_text.splitlines(), start=1):
                if not line.strip():
                    continue
                parts = line.rsplit(",", 1)
                if len(parts) != 2:
                    invalid_lines.append(line_no)
                    continue
                programme = parts[0].strip()
                try:
                    closing = float(parts[1].strip().replace("%", ""))
                    if not programme or not 0 <= closing <= 100:
                        raise ValueError
                except ValueError:
                    invalid_lines.append(line_no)
                    continue
                gap = ap_aggregate - closing
                if gap >= 2:
                    assessment = "Above previous closing merit"
                elif gap >= -2:
                    assessment = "Close to previous closing merit"
                else:
                    assessment = "Below previous closing merit"
                comparisons.append({
                    "Programme": programme,
                    "Previous closing merit": f"{closing:.2f}%",
                    "Your aggregate": f"{ap_aggregate:.2f}%",
                    "Difference": f"{gap:+.2f}%",
                    "Comparison": assessment
                })
            if invalid_lines:
                st.error("Please correct these lines. Use the format: Programme name, 85.50. Invalid line(s): " + ", ".join(map(str, invalid_lines)))
            if comparisons:
                st.dataframe(comparisons, use_container_width=True, hide_index=True)
                st.caption("This is a comparison with the closing figures you entered, not a probability of admission. Eligibility, test validity, seats, quota, campus and category also matter.")
            elif not invalid_lines:
                st.info("Enter at least one programme and closing-merit figure to compare.")

    st.markdown("### Admission checklist")
    st.checkbox("I checked the current eligibility criteria for my chosen programme.")
    st.checkbox("I checked the correct campus, quota and admission category.")
    st.checkbox("I checked the official merit list year and round.")
    st.checkbox("I checked the application deadline and required entry test.")
    st.caption("Always confirm details on the university's official admissions website. This tool does not guarantee admission.")
