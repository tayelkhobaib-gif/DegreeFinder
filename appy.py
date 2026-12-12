
import streamlit as st

st.set_page_config(
    page_title="DegreeFinder",
    page_icon="🎓",
    layout="wide"
)

# =====================================================
# DEGREE FINDER DATABASE
# =====================================================

degrees = {
    "Computer Science": {
        "groups": ["ICS", "Pre-Engineering"],
        "subjects": ["Computer Science", "Mathematics"],
        "interests": ["Technology", "Problem Solving", "Programming"],
        "careers": ["Technology", "Research"],
        "strengths": ["Mathematics", "Computer Science"],
        "learning": ["Problem-solving exercises", "A mixture of everything"],
        "work": ["Both independently and in a team", "Working independently"],
        "priorities": ["Job opportunities", "Creativity and innovation"]
    },
    "Data Science": {
        "groups": ["ICS", "Pre-Engineering"],
        "subjects": ["Mathematics", "Computer Science", "Statistics"],
        "interests": ["Technology", "Problem Solving", "Data Analysis"],
        "careers": ["Technology", "Research"],
        "strengths": ["Mathematics", "Computer Science"],
        "learning": ["Problem-solving exercises", "A mixture of everything"],
        "work": ["Both independently and in a team", "Working independently"],
        "priorities": ["Job opportunities", "Research opportunities"]
    },
    "Artificial Intelligence": {
        "groups": ["ICS", "Pre-Engineering"],
        "subjects": ["Mathematics", "Computer Science", "Physics"],
        "interests": ["Technology", "Problem Solving", "Research"],
        "careers": ["Technology", "Research"],
        "strengths": ["Mathematics", "Computer Science", "Physics"],
        "learning": ["Problem-solving exercises", "A mixture of everything"],
        "work": ["Both independently and in a team"],
        "priorities": ["Creativity and innovation", "Research opportunities"]
    },
    "Software Engineering": {
        "groups": ["ICS", "Pre-Engineering"],
        "subjects": ["Computer Science", "Mathematics"],
        "interests": ["Technology", "Programming", "Creativity"],
        "careers": ["Technology"],
        "strengths": ["Mathematics", "Computer Science"],
        "learning": ["Practical activities and experiments", "Problem-solving exercises"],
        "work": ["Both independently and in a team"],
        "priorities": ["Job opportunities", "Creativity and innovation"]
    },
    "Electrical Engineering": {
        "groups": ["Pre-Engineering", "ICS"],
        "subjects": ["Physics", "Mathematics"],
        "interests": ["Technology", "Problem Solving"],
        "careers": ["Technology", "Research"],
        "strengths": ["Physics", "Mathematics"],
        "learning": ["Practical activities and experiments", "Problem-solving exercises"],
        "work": ["Both independently and in a team"],
        "priorities": ["Job opportunities", "Creativity and innovation"]
    },
    "Biotechnology": {
        "groups": ["Pre-Medical"],
        "subjects": ["Biology", "Chemistry"],
        "interests": ["Research", "Science"],
        "careers": ["Healthcare", "Research"],
        "strengths": ["Biology", "Chemistry"],
        "learning": ["Practical activities and experiments", "Reading and theoretical concepts"],
        "work": ["Both independently and in a team"],
        "priorities": ["Research opportunities", "Helping society"]
    },
    "Psychology": {
        "groups": ["Pre-Medical", "ICS", "FA", "I.Com", "Other"],
        "subjects": ["Psychology", "Biology"],
        "interests": ["Helping People", "Research"],
        "careers": ["Healthcare", "Education"],
        "strengths": ["Biology", "English and communication"],
        "learning": ["Reading and theoretical concepts", "A mixture of everything"],
        "work": ["Working in a team", "Both independently and in a team"],
        "priorities": ["Helping society", "Research opportunities"]
    },
    "Business Administration": {
        "groups": ["I.Com", "ICS", "Pre-Engineering", "FA", "Other"],
        "subjects": ["Business Studies", "Economics", "Mathematics"],
        "interests": ["Business", "Management", "Creativity"],
        "careers": ["Business", "Entrepreneurship"],
        "strengths": ["Business Studies", "Mathematics", "English and communication"],
        "learning": ["Practical activities and experiments", "A mixture of everything"],
        "work": ["Working in a team", "Both independently and in a team"],
        "priorities": ["Entrepreneurship", "Financial independence", "Job opportunities"]
    },
    "Economics": {
        "groups": ["ICS", "I.Com", "FA", "Pre-Engineering", "Other"],
        "subjects": ["Economics", "Mathematics"],
        "interests": ["Research", "Problem Solving", "Business"],
        "careers": ["Business", "Research"],
        "strengths": ["Mathematics", "Business Studies"],
        "learning": ["Reading and theoretical concepts", "Problem-solving exercises"],
        "work": ["Working independently", "Both independently and in a team"],
        "priorities": ["Research opportunities", "Financial independence"]
    },
    "Doctor of Physical Therapy": {
        "groups": ["Pre-Medical"],
        "subjects": ["Biology", "Chemistry"],
        "interests": ["Helping People", "Science"],
        "careers": ["Healthcare"],
        "strengths": ["Biology", "Chemistry"],
        "learning": ["Practical activities and experiments", "A mixture of everything"],
        "work": ["Both independently and in a team"],
        "priorities": ["Helping society", "Job opportunities"]
    }
}

# =====================================================
# ACADEMIC FIELD CATALOGUE
# =====================================================

field_catalogue = {
    "Computing and Technology": [
        "Computer Science",
        "Data Science",
        "Artificial Intelligence",
        "Software Engineering",
        "Cyber Security",
        "Information Technology",
        "Information Systems",
        "Computer Engineering",
        "Robotics",
        "Game Development"
    ],
    "Engineering": [
        "Electrical Engineering",
        "Mechanical Engineering",
        "Civil Engineering",
        "Chemical Engineering",
        "Biomedical Engineering",
        "Aerospace Engineering",
        "Mechatronics",
        "Environmental Engineering",
        "Industrial Engineering",
        "Petroleum Engineering"
    ],
    "Medical and Health Sciences": [
        "Medicine (MBBS)",
        "Dentistry (BDS)",
        "Pharmacy",
        "Nursing",
        "Doctor of Physical Therapy",
        "Medical Laboratory Technology",
        "Public Health",
        "Nutrition",
        "Radiology",
        "Veterinary Medicine"
    ],
    "Business and Economics": [
        "Business Administration",
        "Accounting and Finance",
        "Economics",
        "Marketing",
        "Human Resource Management",
        "Supply Chain Management",
        "Entrepreneurship",
        "Banking",
        "International Business",
        "Project Management"
    ],
    "Natural and Applied Sciences": [
        "Mathematics",
        "Physics",
        "Chemistry",
        "Biology",
        "Biotechnology",
        "Microbiology",
        "Biochemistry",
        "Statistics",
        "Environmental Science",
        "Geology"
    ],
    "Arts and Design": [
        "Fine Arts",
        "Graphic Design",
        "Fashion Design",
        "Interior Design",
        "Architecture",
        "Product Design",
        "Media Studies",
        "Film and Television",
        "Animation",
        "Photography"
    ],
    "Social Sciences and Humanities": [
        "Psychology",
        "Sociology",
        "Political Science",
        "International Relations",
        "History",
        "English Literature",
        "Linguistics",
        "Philosophy",
        "Anthropology",
        "Development Studies"
    ],
    "Education and Law": [
        "Education",
        "Early Childhood Education",
        "Special Education",
        "Educational Leadership",
        "Law (LLB)",
        "Criminology",
        "Legal Studies",
        "Public Administration",
        "Public Policy",
        "Library and Information Science"
    ],
    "Agriculture and Environment": [
        "Agriculture",
        "Food Science",
        "Forestry",
        "Horticulture",
        "Agricultural Engineering",
        "Animal Sciences",
        "Fisheries",
        "Water Resource Management",
        "Climate Science",
        "Soil Science"
    ],
    "Other Professional Fields": [
        "Architecture",
        "Tourism and Hospitality",
        "Sports Sciences",
        "Journalism",
        "Communication",
        "Islamic Studies",
        "International Development",
        "Aviation Management",
        "Maritime Studies",
        "Public Relations"
    ]
}

# =====================================================
# UNIVERSITY DATABASE
# Format: name, city, website
# =====================================================

universities = []

def add_universities(country, entries):
    for name, city, website in entries:
        universities.append({
            "name": name,
            "country": country,
            "city": city,
            "website": website
        })

# ---------------- PAKISTAN: 15 ----------------

add_universities("Pakistan", [
    ("National University of Sciences and Technology", "Islamabad", "https://nust.edu.pk/"),
    ("Lahore University of Management Sciences", "Lahore", "https://lums.edu.pk/"),
    ("Ghulam Ishaq Khan Institute", "Topi", "https://giki.edu.pk/"),
    ("Pakistan Institute of Engineering and Applied Sciences", "Islamabad", "https://www.pieas.edu.pk/"),
    ("University of Engineering and Technology Lahore", "Lahore", "https://www.uet.edu.pk/"),
    ("FAST National University", "Multiple cities", "https://www.nu.edu.pk/"),
    ("COMSATS University Islamabad", "Multiple cities", "https://www.comsats.edu.pk/"),
    ("University of the Punjab", "Lahore", "https://www.pu.edu.pk/"),
    ("Aga Khan University", "Karachi", "https://www.aku.edu/"),
    ("Institute of Business Administration", "Karachi", "https://www.iba.edu.pk/"),
    ("NED University of Engineering and Technology", "Karachi", "https://www.neduet.edu.pk/"),
    ("Quaid-i-Azam University", "Islamabad", "https://qau.edu.pk/"),
    ("University of Agriculture Faisalabad", "Faisalabad", "https://www.uaf.edu.pk/"),
    ("Government College University Lahore", "Lahore", "https://gcu.edu.pk/"),
    ("University of Karachi", "Karachi", "https://www.uok.edu.pk/")
])

# ---------------- USA: 10 ----------------

add_universities("USA", [
    ("Massachusetts Institute of Technology", "Cambridge", "https://www.mit.edu/"),
    ("Stanford University", "Stanford", "https://www.stanford.edu/"),
    ("Harvard University", "Cambridge", "https://www.harvard.edu/"),
    ("University of California Berkeley", "Berkeley", "https://www.berkeley.edu/"),
    ("California Institute of Technology", "Pasadena", "https://www.caltech.edu/"),
    ("Princeton University", "Princeton", "https://www.princeton.edu/"),
    ("Yale University", "New Haven", "https://www.yale.edu/"),
    ("Columbia University", "New York", "https://www.columbia.edu/"),
    ("University of California Los Angeles", "Los Angeles", "https://www.ucla.edu/"),
    ("Carnegie Mellon University", "Pittsburgh", "https://www.cmu.edu/")
])

# ---------------- UK: 10 ----------------

add_universities("UK", [
    ("University of Oxford", "Oxford", "https://www.ox.ac.uk/"),
    ("University of Cambridge", "Cambridge", "https://www.cam.ac.uk/"),
    ("Imperial College London", "London", "https://www.imperial.ac.uk/"),
    ("University College London", "London", "https://www.ucl.ac.uk/"),
    ("University of Edinburgh", "Edinburgh", "https://www.ed.ac.uk/"),
    ("University of Manchester", "Manchester", "https://www.manchester.ac.uk/"),
    ("King's College London", "London", "https://www.kcl.ac.uk/"),
    ("London School of Economics", "London", "https://www.lse.ac.uk/"),
    ("University of Warwick", "Coventry", "https://warwick.ac.uk/"),
    ("University of Bristol", "Bristol", "https://www.bristol.ac.uk/")
])

# ---------------- CANADA: 10 ----------------

add_universities("Canada", [
    ("University of Toronto", "Toronto", "https://www.utoronto.ca/"),
    ("University of British Columbia", "Vancouver", "https://www.ubc.ca/"),
    ("McGill University", "Montreal", "https://www.mcgill.ca/"),
    ("University of Waterloo", "Waterloo", "https://uwaterloo.ca/"),
    ("University of Alberta", "Edmonton", "https://www.ualberta.ca/"),
    ("McMaster University", "Hamilton", "https://www.mcmaster.ca/"),
    ("University of Montreal", "Montreal", "https://www.umontreal.ca/"),
    ("Queen's University", "Kingston", "https://www.queensu.ca/"),
    ("University of Calgary", "Calgary", "https://www.ucalgary.ca/"),
    ("University of Ottawa", "Ottawa", "https://www.uottawa.ca/")
])

# ---------------- AUSTRALIA: 10 ----------------

add_universities("Australia", [
    ("University of Melbourne", "Melbourne", "https://www.unimelb.edu.au/"),
    ("Australian National University", "Canberra", "https://www.anu.edu.au/"),
    ("University of Sydney", "Sydney", "https://www.sydney.edu.au/"),
    ("University of New South Wales", "Sydney", "https://www.unsw.edu.au/"),
    ("Monash University", "Melbourne", "https://www.monash.edu/"),
    ("University of Queensland", "Brisbane", "https://www.uq.edu.au/"),
    ("University of Adelaide", "Adelaide", "https://www.adelaide.edu.au/"),
    ("University of Western Australia", "Perth", "https://www.uwa.edu.au/"),
    ("RMIT University", "Melbourne", "https://www.rmit.edu.au/"),
    ("Deakin University", "Geelong", "https://www.deakin.edu.au/")
])

# ---------------- GERMANY: 10 ----------------

add_universities("Germany", [
    ("Technical University of Munich", "Munich", "https://www.tum.de/"),
    ("Ludwig Maximilian University of Munich", "Munich", "https://www.lmu.de/"),
    ("Heidelberg University", "Heidelberg", "https://www.uni-heidelberg.de/"),
    ("RWTH Aachen University", "Aachen", "https://www.rwth-aachen.de/"),
    ("Humboldt University of Berlin", "Berlin", "https://www.hu-berlin.de/"),
    ("Free University of Berlin", "Berlin", "https://www.fu-berlin.de/"),
    ("Karlsruhe Institute of Technology", "Karlsruhe", "https://www.kit.edu/"),
    ("Technical University of Berlin", "Berlin", "https://www.tu.berlin/"),
    ("University of Freiburg", "Freiburg", "https://uni-freiburg.de/"),
    ("University of Bonn", "Bonn", "https://www.uni-bonn.de/")
])

# ---------------- ITALY: 10 ----------------

add_universities("Italy", [
    ("University of Bologna", "Bologna", "https://www.unibo.it/"),
    ("Sapienza University of Rome", "Rome", "https://www.uniroma1.it/"),
    ("Politecnico di Milano", "Milan", "https://www.polimi.it/"),
    ("University of Padua", "Padua", "https://www.unipd.it/"),
    ("University of Pisa", "Pisa", "https://www.unipi.it/"),
    ("University of Milan", "Milan", "https://www.unimi.it/"),
    ("University of Turin", "Turin", "https://www.unito.it/"),
    ("University of Trento", "Trento", "https://www.unitn.it/"),
    ("University of Florence", "Florence", "https://www.unifi.it/"),
    ("University of Naples Federico II", "Naples", "https://www.unina.it/")
])

# ---------------- CHINA: 10 ----------------

add_universities("China", [
    ("Tsinghua University", "Beijing", "https://www.tsinghua.edu.cn/"),
    ("Peking University", "Beijing", "https://english.pku.edu.cn/"),
    ("Fudan University", "Shanghai", "https://www.fudan.edu.cn/en/"),
    ("Shanghai Jiao Tong University", "Shanghai", "https://en.sjtu.edu.cn/"),
    ("Zhejiang University", "Hangzhou", "https://www.zju.edu.cn/english/"),
    ("University of Science and Technology of China", "Hefei", "https://en.ustc.edu.cn/"),
    ("Nanjing University", "Nanjing", "https://www.nju.edu.cn/EN/"),
    ("Wuhan University", "Wuhan", "https://en.whu.edu.cn/"),
    ("Tongji University", "Shanghai", "https://en.tongji.edu.cn/"),
    ("Harbin Institute of Technology", "Harbin", "https://en.hit.edu.cn/")
])

# ---------------- MALAYSIA: 10 ----------------

add_universities("Malaysia", [
    ("University of Malaya", "Kuala Lumpur", "https://www.um.edu.my/"),
    ("Universiti Putra Malaysia", "Serdang", "https://upm.edu.my/"),
    ("Universiti Kebangsaan Malaysia", "Bangi", "https://www.ukm.my/"),
    ("Universiti Sains Malaysia", "Penang", "https://www.usm.my/"),
    ("Universiti Teknologi Malaysia", "Johor Bahru", "https://www.utm.my/"),
    ("Taylor's University", "Subang Jaya", "https://university.taylors.edu.my/"),
    ("Sunway University", "Petaling Jaya", "https://sunwayuniversity.edu.my/"),
    ("UCSI University", "Kuala Lumpur", "https://www.ucsiuniversity.edu.my/"),
    ("International Islamic University Malaysia", "Gombak", "https://www.iium.edu.my/"),
    ("Multimedia University", "Cyberjaya", "https://www.mmu.edu.my/")
])

# ---------------- TURKEY: 10 ----------------

add_universities("Turkey", [
    ("Bogazici University", "Istanbul", "https://www.boun.edu.tr/en_US"),
    ("Middle East Technical University", "Ankara", "https://www.metu.edu.tr/"),
    ("Istanbul Technical University", "Istanbul", "https://www.itu.edu.tr/en"),
    ("Koc University", "Istanbul", "https://www.ku.edu.tr/en/"),
    ("Sabanci University", "Istanbul", "https://www.sabanciuniv.edu/en"),
    ("Bilkent University", "Ankara", "https://w3.bilkent.edu.tr/"),
    ("Hacettepe University", "Ankara", "https://www.hacettepe.edu.tr/english/"),
    ("Ankara University", "Ankara", "https://www.ankara.edu.tr/"),
    ("Istanbul University", "Istanbul", "https://www.istanbul.edu.tr/"),
    ("Ege University", "Izmir", "https://www.ege.edu.tr/eng/")
])

# ---------------- UAE: 10 ----------------

add_universities("UAE", [
    ("United Arab Emirates University", "Al Ain", "https://www.uaeu.ac.ae/"),
    ("Khalifa University", "Abu Dhabi", "https://www.ku.ac.ae/"),
    ("American University of Sharjah", "Sharjah", "https://www.aus.edu/"),
    ("University of Sharjah", "Sharjah", "https://www.sharjah.ac.ae/"),
    ("Abu Dhabi University", "Abu Dhabi", "https://www.adu.ac.ae/"),
    ("Zayed University", "Abu Dhabi", "https://www.zu.ac.ae/"),
    ("NYU Abu Dhabi", "Abu Dhabi", "https://nyuad.nyu.edu/"),
    ("Ajman University", "Ajman", "https://www.ajman.ac.ae/"),
    ("Heriot-Watt University Dubai", "Dubai", "https://www.hw.ac.uk/dubai/"),
    ("University of Dubai", "Dubai", "https://www.ud.ac.ae/")
])

# ---------------- SAUDI ARABIA: 10 ----------------

add_universities("Saudi Arabia", [
    ("King Saud University", "Riyadh", "https://ksu.edu.sa/en"),
    ("King Fahd University of Petroleum and Minerals", "Dhahran", "https://www.kfupm.edu.sa/"),
    ("King Abdullah University of Science and Technology", "Thuwal", "https://www.kaust.edu.sa/"),
    ("King Abdulaziz University", "Jeddah", "https://www.kau.edu.sa/"),
    ("Imam Abdulrahman Bin Faisal University", "Dammam", "https://www.iau.edu.sa/en"),
    ("Umm Al-Qura University", "Makkah", "https://uqu.edu.sa/en"),
    ("King Khalid University", "Abha", "https://www.kku.edu.sa/en"),
    ("Taibah University", "Madinah", "https://www.taibahu.edu.sa/"),
    ("Princess Nourah bint Abdulrahman University", "Riyadh", "https://www.pnu.edu.sa/en"),
    ("Alfaisal University", "Riyadh", "https://alfaisal.edu/")
])

# =====================================================
# SIDEBAR NAVIGATION
# =====================================================

st.sidebar.title("🎓 DegreeFinder")

page = st.sidebar.radio(
    "Navigate",
    [
        "Home",
        "Degree Recommendations",
        "University Explorer",
        "Degree Catalogue"
    ]
)

# =====================================================
# HOME
# =====================================================

if page == "Home":

    st.title("🎓 Welcome to DegreeFinder")

    st.subheader("Discover Your Educational Future")

    st.write(
        "Explore academic fields, discover suitable degrees, "
        "and find universities in Pakistan and around the world."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Universities", len(universities))
    col2.metric("Countries", len(set(u["country"] for u in universities)))
    col3.metric("Academic Fields", len(field_catalogue))

    st.divider()

    st.subheader("Explore DegreeFinder")

    st.write("🎯 Degree Recommendations")
    st.write("🌍 University Explorer")
    st.write("📚 Degree Catalogue")

    st.info(
        "University programme, fee and admission details should "
        "always be checked on the official university website."
    )

# =====================================================
# UNIVERSITY EXPLORER
# =====================================================

elif page == "University Explorer":

    st.title("🌍 Global University Explorer")

    st.write(
        "Search universities in Pakistan and 11 international countries."
    )

    countries = sorted(set(u["country"] for u in universities))

    col1, col2 = st.columns(2)

    with col1:
        selected_country = st.selectbox(
            "Select Country",
            ["All Countries"] + countries
        )

    with col2:
        search_name = st.text_input("Search University")

    st.divider()

    results = []

    for university in universities:

        country_match = (
            selected_country == "All Countries"
            or university["country"] == selected_country
        )

        name_match = (
            search_name.lower() in university["name"].lower()
        )

        if country_match and name_match:
            results.append(university)

    st.subheader("University Results")

    st.write("Universities found:", len(results))

    for university in results:

        with st.expander("🎓 " + university["name"]):

            st.write("**Country:**", university["country"])
            st.write("**City:**", university["city"])

            st.write(
                "**Institution:** University profile directory entry"
            )

            st.markdown(
                "[Visit Official University Website]("
                + university["website"]
                + ")"
            )

            st.info(
                "Check the official website for current programmes, "
                "campus information, fees and admission requirements."
            )

    st.divider()

    st.caption(
        "Directory entries are starting points for research. "
        "The inclusion of a university does not verify a particular "
        "programme, campus or admission route."
    )

# =====================================================
# DEGREE CATALOGUE
# =====================================================

elif page == "Degree Catalogue":

    st.title("📚 Global Degree Catalogue")

    st.write(
        "Explore major academic fields and examples of degrees "
        "available around the world."
    )

    selected_field = st.selectbox(
        "Choose an Academic Field",
        list(field_catalogue.keys())
    )

    st.subheader(selected_field)

    for degree in field_catalogue[selected_field]:
        st.write("•", degree)

    st.divider()

    st.subheader("Study Levels")

    st.write("**Bachelor's:** Undergraduate university study.")
    st.write("**Master's:** Advanced study after a Bachelor's degree.")
    st.write("**Doctoral / PhD:** Research-focused advanced study.")

    st.warning(
        "This is a broad field catalogue, not a verified list "
        "of programmes offered by every university."
    )

# =====================================================
# DEGREE RECOMMENDATIONS
# =====================================================

else:

    st.title("🎯 Degree Recommendations")

    st.write(
        "Complete the questionnaire to discover degrees "
        "that may match your academic background and interests."
    )

    with st.form("student_form"):

        st.header("1. Academic Information")

        name = st.text_input("Your Name")

        matric_total = st.number_input(
            "Matric Total Marks",
            min_value=1,
            value=1200
        )

        matric_obtained = st.number_input(
            "Matric Obtained Marks",
            min_value=0,
            max_value=int(matric_total),
            value=900
        )

        inter_total = st.number_input(
            "Intermediate Total Marks",
            min_value=1,
            value=1200
        )

        inter_obtained = st.number_input(
            "Intermediate Obtained Marks",
            min_value=0,
            max_value=int(inter_total),
            value=950
        )

        group = st.selectbox(
            "Intermediate Group",
            [
                "Pre-Engineering",
                "Pre-Medical",
                "ICS",
                "I.Com",
                "FA",
                "Other"
            ]
        )

        st.header("2. Subject Interests")

        subjects = st.multiselect(
            "Subjects you enjoy",
            [
                "Mathematics",
                "Physics",
                "Chemistry",
                "Biology",
                "Computer Science",
                "Statistics",
                "Business Studies",
                "Economics",
                "Psychology"
            ]
        )

        strengths = st.multiselect(
            "Your strongest subjects",
            [
                "Mathematics",
                "Physics",
                "Chemistry",
                "Biology",
                "Computer Science",
                "Business Studies",
                "English and communication"
            ]
        )

        st.header("3. Personal Interests")

        interests = st.multiselect(
            "What interests you?",
            [
                "Technology",
                "Problem Solving",
                "Programming",
                "Data Analysis",
                "Research",
                "Science",
                "Helping People",
                "Business",
                "Management",
                "Creativity"
            ]
        )

        st.header("4. Learning Style")

        learning_style = st.radio(
            "How do you prefer learning?",
            [
                "Practical activities and experiments",
                "Reading and theoretical concepts",
                "Problem-solving exercises",
                "A mixture of everything"
            ]
        )

        st.header("5. Work Preferences")

        work_style = st.radio(
            "What type of work do you prefer?",
            [
                "Working independently",
                "Working in a team",
                "Both independently and in a team"
            ]
        )

        st.header("6. Career Preferences")

        careers = st.multiselect(
            "Which career fields interest you?",
            [
                "Technology",
                "Healthcare",
                "Research",
                "Business",
                "Education",
                "Entrepreneurship"
            ]
        )

        priorities = st.multiselect(
            "What matters most in your future career?",
            [
                "Job opportunities",
                "Creativity and innovation",
                "Helping society",
                "Research opportunities",
                "Entrepreneurship",
                "Financial independence"
            ]
        )

        submitted = st.form_submit_button(
            "Find My Recommended Degrees"
        )

    # ---------------- CALCULATE RECOMMENDATIONS ----------------

    if submitted:

        if (
            matric_obtained > matric_total
            or inter_obtained > inter_total
            or matric_obtained == 0
            or inter_obtained == 0
        ):

            st.error("Please enter valid academic marks.")

        elif (
            not subjects
            or not strengths
            or not interests
            or not careers
            or not priorities
        ):

            st.warning(
                "Please complete all interest and career sections."
            )

        else:

            matric_percentage = (
                matric_obtained / matric_total
            ) * 100

            inter_percentage = (
                inter_obtained / inter_total
            ) * 100

            st.header("📊 Academic Summary")

            col1, col2 = st.columns(2)

            col1.metric(
                "Matric Percentage",
                f"{matric_percentage:.2f}%"
            )

            col2.metric(
                "Intermediate Percentage",
                f"{inter_percentage:.2f}%"
            )

            weights = {
                "group": 20,
                "subjects": 20,
                "strengths": 15,
                "interests": 20,
                "learning": 5,
                "work": 5,
                "careers": 10,
                "priorities": 5
            }

            scores = {}
            reasons = {}

            for degree, details in degrees.items():

                score = 0
                matched_reasons = []

                if group in details["groups"]:
                    score += weights["group"]
                    matched_reasons.append("Intermediate group")

                matched = [
                    item for item in subjects
                    if item in details["subjects"]
                ]

                if matched:
                    score += weights["subjects"] * len(matched) / len(subjects)
                    matched_reasons.append("subject interests")

                matched = [
                    item for item in strengths
                    if item in details["strengths"]
                ]

                if matched:
                    score += weights["strengths"] * len(matched) / len(strengths)
                    matched_reasons.append("academic strengths")

                matched = [
                    item for item in interests
                    if item in details["interests"]
                ]

                if matched:
                    score += weights["interests"] * len(matched) / len(interests)
                    matched_reasons.append("personal interests")

                if learning_style in details["learning"]:
                    score += weights["learning"]
                    matched_reasons.append("learning style")

                if work_style in details["work"]:
                    score += weights["work"]
                    matched_reasons.append("work preference")

                matched = [
                    item for item in careers
                    if item in details["careers"]
                ]

                if matched:
                    score += weights["careers"] * len(matched) / len(careers)
                    matched_reasons.append("career interests")

                matched = [
                    item for item in priorities
                    if item in details["priorities"]
                ]

                if matched:
                    score += weights["priorities"] * len(matched) / len(priorities)
                    matched_reasons.append("career priorities")

                scores[degree] = round(score)
                reasons[degree] = matched_reasons

            ranked = sorted(
                scores.items(),
                key=lambda item: item[1],
                reverse=True
            )

            st.header("🏆 Your Degree Recommendations")

            count = 0

            for degree, score in ranked:

                if score > 0 and count < 5:

                    st.subheader(degree)

                    st.progress(score / 100)

                    st.write("Interest Match:", score, "/100")

                    st.write(
                        "Matching factors:",
                        ", ".join(reasons[degree])
                    )

                    count += 1

            if count == 0:
                st.warning("No matching degrees found.")

            st.caption(
                "These scores are interest-based suggestions, "
                "not admission predictions or guarantees."
            )



  
         
          


          

         
        
         
      
      
     

        
        

           

