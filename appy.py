import streamlit as st

st.set_page_config(
    page_title="DegreeFinder",
    page_icon="🎓",
    layout="wide"
)

# =====================================================
# SESSION STATE INITIALIZATION
# =====================================================
if "shortlist" not in st.session_state:
    st.session_state.shortlist = []

# =====================================================
# SIDEBAR
# =====================================================
st.sidebar.title("🎓 DegreeFinder")
st.sidebar.caption("Academic & University Discovery Platform")

page = st.sidebar.radio(
    "Navigate",
    ["Home", "Degree Recommendations", "University Explorer"]
)

if st.session_state.shortlist:
    st.sidebar.markdown("---")
    st.sidebar.subheader(f"⭐ Shortlisted ({len(st.session_state.shortlist)})")
    for item in st.session_state.shortlist:
        st.sidebar.write(f"• {item}")
    if st.sidebar.button("Clear Shortlist", use_container_width=True):
        st.session_state.shortlist = []
        st.rerun()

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
    st.title("🎓 Welcome to DegreeFinder")
    st.subheader("Discover the Right Degree & University for Your Future")

    st.write(
        "DegreeFinder helps students match their academic background, strengths, and career goals "
        "with suitable degree programmes and real-world university data across Pakistan and top global destinations."
    )

    m1, m2, m3 = st.columns(3)
    total_unis = sum(len(u) for u in universities.values())
    total_degrees = sum(len(d) for d in degree_fields.values())
    m1.metric("Countries Covered", len(universities))
    m2.metric("Universities Listed", total_unis)
    m3.metric("Degree Programmes", total_degrees)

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
# PAGE 2: UNIVERSITY EXPLORER
# =====================================================
elif page == "University Explorer":
    st.title("🌍 University Explorer")
    st.write("Filter universities by country, budget, institution type, and compare them side by side.")

    # Top Selection Filters
    f1, f2, f3, f4 = st.columns(4)
    with f1:
        country = st.selectbox("Select Country", list(universities.keys()))
    with f2:
        level = st.selectbox("Study Level", ["Bachelor's", "Master's"])
    with f3:
        field = st.selectbox("Academic Field", list(degree_fields.keys()))
    with f4:
        degree = st.selectbox("Degree Programme", degree_fields[field])

    # Search & Budget Filters
    s1, s2, s3 = st.columns([2, 1, 1])
    with s1:
        search_query = st.text_input("🔍 Search by university name or city", placeholder="e.g., Lahore, Munich, MIT...")
    with s2:
        inst_type = st.selectbox("Institution Type", ["All", "Public", "Private"])
    with s3:
        max_budget = st.number_input("Max Annual Tuition (USD)", min_value=0, max_value=100000, value=70000, step=1000)

    st.divider()

    university_list = universities[country]

    # Apply filters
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
# PAGE 3: DEGREE RECOMMENDATIONS
# =====================================================
else:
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

            ranked = sorted(results, key=lambda item: item[1], reverse=True)

            st.divider()
            greeting = f"for {name.strip()}" if name.strip() else ""
            st.header(f"🏆 Top Degree Recommendations {greeting}")

            for index, (degree_name, pct, field_name, reasons) in enumerate(ranked[:5], start=1):
                with st.container(border=True):
                    top_col1, top_col2 = st.columns([3, 1])
                    top_col1.subheader(f"{index}. {degree_name}")
                    top_col2.metric("Match Score", f"{pct}%")

                    st.progress(min(pct / 100, 1.0))
                    st.write(f"**Academic Field:** {field_name}")
                    if reasons:
                        st.write("**Matched on:** " + ", ".join(reasons))

            st.caption(
                "Disclaimer: Match percentages reflect alignment with your stated interests and academic track. "
                "Always verify specific entry test and subject prerequisites with your target university."
            )

 
   
  

        
