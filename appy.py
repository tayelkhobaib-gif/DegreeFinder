
import streamlit as st

st.set_page_config(
    page_title="DegreeFinder",
    page_icon="🎓",
    layout="wide"
)

# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.title("🎓 DegreeFinder")

page = st.sidebar.radio(
    "Navigate",
    ["Home", "Degree Recommendations", "University Explorer"]
)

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
        "Nursing", "Physiotherapy", "Public Health",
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
# UNIVERSITY DATABASE
# Format: University name : City
# =====================================================

universities = {
    "Pakistan": {
        "University of the Punjab": "Lahore",
        "UET Lahore": "Lahore",
        "National University of Sciences and Technology": "Islamabad",
        "COMSATS University Islamabad": "Islamabad",
        "Lahore University of Management Sciences": "Lahore",
        "Quaid-i-Azam University": "Islamabad",
        "Government College University Lahore": "Lahore",
        "Information Technology University": "Lahore",
        "FAST National University": "Islamabad / Multiple campuses",
        "University of Central Punjab": "Lahore",
        "University of Lahore": "Lahore",
        "Air University": "Islamabad",
        "Bahria University": "Islamabad / Multiple campuses",
        "University of Karachi": "Karachi",
        "Institute of Business Administration Karachi": "Karachi"
    },

    "United States": {
        "Massachusetts Institute of Technology": "Cambridge, Massachusetts",
        "Stanford University": "Stanford, California",
        "Harvard University": "Cambridge, Massachusetts",
        "University of California, Berkeley": "Berkeley, California",
        "Carnegie Mellon University": "Pittsburgh, Pennsylvania",
        "Georgia Institute of Technology": "Atlanta, Georgia",
        "University of Michigan": "Ann Arbor, Michigan",
        "University of Texas at Austin": "Austin, Texas",
        "University of Illinois Urbana-Champaign": "Illinois",
        "New York University": "New York"
    },

    "United Kingdom": {
        "University of Oxford": "Oxford",
        "University of Cambridge": "Cambridge",
        "Imperial College London": "London",
        "University College London": "London",
        "University of Manchester": "Manchester",
        "University of Edinburgh": "Edinburgh",
        "King's College London": "London",
        "University of Warwick": "Coventry",
        "University of Bristol": "Bristol",
        "University of Glasgow": "Glasgow"
    },

    "Canada": {
        "University of Toronto": "Toronto",
        "University of British Columbia": "Vancouver",
        "McGill University": "Montreal",
        "University of Waterloo": "Waterloo",
        "University of Alberta": "Edmonton",
        "McMaster University": "Hamilton",
        "University of Montreal": "Montreal",
        "University of Ottawa": "Ottawa",
        "Queen's University": "Kingston",
        "Simon Fraser University": "Burnaby"
    },

    "Australia": {
        "University of Melbourne": "Melbourne",
        "University of Sydney": "Sydney",
        "Australian National University": "Canberra",
        "University of New South Wales": "Sydney",
        "Monash University": "Melbourne",
        "University of Queensland": "Brisbane",
        "University of Western Australia": "Perth",
        "University of Adelaide": "Adelaide",
        "RMIT University": "Melbourne",
        "Deakin University": "Victoria"
    },

    "Germany": {
        "Technical University of Munich": "Munich",
        "Ludwig Maximilian University of Munich": "Munich",
        "Heidelberg University": "Heidelberg",
        "RWTH Aachen University": "Aachen",
        "Humboldt University of Berlin": "Berlin",
        "Free University of Berlin": "Berlin",
        "Karlsruhe Institute of Technology": "Karlsruhe",
        "Technical University of Berlin": "Berlin",
        "University of Freiburg": "Freiburg",
        "University of Bonn": "Bonn"
    },

    "Italy": {
        "University of Bologna": "Bologna",
        "Sapienza University of Rome": "Rome",
        "University of Padua": "Padua",
        "Politecnico di Milano": "Milan",
        "University of Milan": "Milan",
        "University of Pisa": "Pisa",
        "University of Turin": "Turin",
        "University of Trento": "Trento",
        "University of Florence": "Florence",
        "Politecnico di Torino": "Turin"
    },

    "Turkey": {
        "Middle East Technical University": "Ankara",
        "Bilkent University": "Ankara",
        "Koç University": "Istanbul",
        "Sabancı University": "Istanbul",
        "Istanbul Technical University": "Istanbul",
        "Boğaziçi University": "Istanbul",
        "Hacettepe University": "Ankara",
        "Ankara University": "Ankara",
        "Yıldız Technical University": "Istanbul",
        "Istanbul University": "Istanbul"
    },

    "China": {
        "Tsinghua University": "Beijing",
        "Peking University": "Beijing",
        "Fudan University": "Shanghai",
        "Shanghai Jiao Tong University": "Shanghai",
        "Zhejiang University": "Hangzhou",
        "University of Science and Technology of China": "Hefei",
        "Nanjing University": "Nanjing",
        "Wuhan University": "Wuhan",
        "Tongji University": "Shanghai",
        "Harbin Institute of Technology": "Harbin"
    },

    "Malaysia": {
        "University of Malaya": "Kuala Lumpur",
        "Universiti Putra Malaysia": "Serdang",
        "Universiti Kebangsaan Malaysia": "Bangi",
        "Universiti Sains Malaysia": "Penang",
        "Universiti Teknologi Malaysia": "Johor Bahru",
        "Taylor's University": "Subang Jaya",
        "Sunway University": "Bandar Sunway",
        "Monash University Malaysia": "Bandar Sunway",
        "Multimedia University": "Cyberjaya",
        "Asia Pacific University": "Kuala Lumpur"
    },

    "Saudi Arabia": {
        "King Saud University": "Riyadh",
        "King Abdulaziz University": "Jeddah",
        "King Fahd University of Petroleum and Minerals": "Dhahran",
        "King Abdullah University of Science and Technology": "Thuwal",
        "Imam Abdulrahman Bin Faisal University": "Dammam",
        "Umm Al-Qura University": "Makkah",
        "Princess Nourah bint Abdulrahman University": "Riyadh",
        "Prince Sultan University": "Riyadh",
        "Alfaisal University": "Riyadh",
        "Taibah University": "Madinah"
    },

    "United Arab Emirates": {
        "United Arab Emirates University": "Al Ain",
        "Khalifa University": "Abu Dhabi",
        "American University of Sharjah": "Sharjah",
        "University of Sharjah": "Sharjah",
        "American University in Dubai": "Dubai",
        "Abu Dhabi University": "Abu Dhabi",
        "Zayed University": "Abu Dhabi / Dubai",
        "Ajman University": "Ajman",
        "Heriot-Watt University Dubai": "Dubai",
        "University of Dubai": "Dubai"
    }
}

# =====================================================
# UNIVERSITY INFORMATION
# =====================================================

def show_university_details(name, city, country, degree, level):

    st.markdown("---")
    st.subheader("🎓 " + name)

    st.write("**Country:**", country)
    st.write("**Location:**", city)
    st.write("**Selected study level:**", level)
    st.write("**Degree being explored:**", degree)

    st.markdown("### 📚 Academic Information")

    st.write(
        "This university is included in the initial DegreeFinder "
        "directory. Check its official programme catalogue to confirm "
        "whether the selected degree is available at the required level "
        "and campus."
    )

    st.write("**Academic fields to investigate:**")
    st.write(
        "Computing, Engineering, Medical and Health Sciences, "
        "Business, Natural Sciences, Social Sciences, Arts, "
        "Humanities, Law, Education, Architecture and Agriculture."
    )

    st.markdown("### 💰 Tuition Fees")

    st.warning(
        "Fee information is pending verification. Tuition can differ "
        "according to degree, study level, campus and international "
        "student status."
    )

    st.markdown("### 📝 Admission Requirements")

    st.info(
        "Check the official programme page for previous qualifications, "
        "required subjects, minimum grades, entrance examinations and "
        "English-language requirements."
    )

    st.markdown("### 🏅 Scholarships")

    st.write(
        "Scholarship information is pending verification. Students "
        "should investigate merit-based scholarships, need-based "
        "financial assistance and international student scholarships."
    )

    st.markdown("### 🏫 Campus Facilities")

    st.write(
        "Facilities to investigate include libraries, laboratories, "
        "research centres, student accommodation, sports facilities, "
        "career services and international student support."
    )

    st.caption(
        "Verification status: Initial directory entry. "
        "Official programme, fee and admission details have not yet "
        "been independently verified."
    )


# =====================================================
# HOME PAGE
# =====================================================

if page == "Home":

    st.title("🎓 Welcome to DegreeFinder")

    st.subheader("Discover the Degree That Matches Your Future")

    st.write(
        "DegreeFinder helps students explore degree options, "
        "discover universities in Pakistan and abroad, and "
        "understand admission information."
    )

    st.success(
        "Explore universities, compare institutions and discover "
        "possible degree pathways."
    )

    st.markdown("### 🌍 Countries Included")

    st.write(", ".join(universities.keys()))

    st.markdown("### 📚 Academic Fields")

    for field in degree_fields:
        st.write("•", field)


# =====================================================
# UNIVERSITY EXPLORER
# =====================================================

elif page == "University Explorer":

    st.title("🌍 University Explorer")

    st.write(
        "Explore universities in Pakistan and around the world."
    )

    country = st.selectbox(
        "Select a country",
        list(universities.keys())
    )

    level = st.selectbox(
        "Select study level",
        ["Bachelor's", "Master's"]
    )

    field = st.selectbox(
        "Select academic field",
        list(degree_fields.keys())
    )

    degree = st.selectbox(
        "Select degree programme",
        degree_fields[field]
    )

    st.divider()

    university_list = universities[country]

    st.subheader(
        f"Universities in {country}"
    )

    st.write(
        f"**Selected field:** {field}"
    )

    st.write(
        f"**Selected degree:** {degree}"
    )

    st.write(
        f"**Study level:** {level}"
    )

    st.caption(
        "The university list is a starting directory. "
        "It does not confirm that every university offers the selected "
        "degree. Programme availability must be checked separately."
    )

    selected_universities = st.multiselect(
        "Select up to 3 universities to compare",
        list(university_list.keys()),
        max_selections=3
    )

    st.markdown("### 🏛️ University Profiles")

    for index, (name, city) in enumerate(
        university_list.items(), start=1
    ):

        with st.expander(f"{index}. {name}"):

            show_university_details(
                name,
                city,
                country,
                degree,
                level
            )

    if selected_universities:

        st.divider()
        st.subheader("⚖️ Compare Universities")

        comparison_data = []

        for name in selected_universities:

            comparison_data.append({
                "University": name,
                "Location": university_list[name],
                "Country": country,
                "Study level": level,
                "Degree": degree,
                "Fees": "To be verified",
                "Admission": "To be verified",
                "Scholarships": "To be verified",
                "Facilities": "To be verified"
            })

        st.dataframe(
            comparison_data,
            use_container_width=True,
            hide_index=True
        )


# =====================================================
# DEGREE RECOMMENDATIONS
# =====================================================

else:

    st.title("🎯 Degree Recommendation System")

    st.write(
        "Answer the following questions to explore degrees "
        "that may match your interests and academic preferences."
    )

    with st.form("recommendation_form"):

        name = st.text_input("Enter your name")

        group = st.selectbox(
            "Intermediate group",
            [
                "Pre-Engineering",
                "Pre-Medical",
                "ICS",
                "I.Com",
                "FA",
                "Other"
            ]
        )

        subjects = st.multiselect(
            "Which subjects do you enjoy?",
            [
                "Mathematics", "Physics", "Chemistry",
                "Biology", "Computer Science", "Statistics",
                "Business Studies", "Economics", "Psychology",
                "English"
            ]
        )

        interests = st.multiselect(
            "What are your interests?",
            [
                "Technology", "Programming", "Research",
                "Helping People", "Business", "Management",
                "Creativity", "Problem Solving", "Science",
                "Communication", "Design"
            ]
        )

        strengths = st.multiselect(
            "What are your strengths?",
            [
                "Mathematics", "Physics", "Chemistry",
                "Biology", "Computer Science", "Communication",
                "Creativity", "Business"
            ]
        )

        careers = st.multiselect(
            "Which career fields interest you?",
            [
                "Technology", "Healthcare", "Research",
                "Business", "Education", "Engineering",
                "Creative Industries", "Law", "Agriculture"
            ]
        )

        submitted = st.form_submit_button(
            "Find My Degree Recommendations"
        )

    if submitted:

        if not subjects or not interests or not strengths or not careers:

            st.warning(
                "Please complete all sections to receive recommendations."
            )

        else:

            degree_profiles = {

                "Computer Science": {
                    "groups": ["ICS", "Pre-Engineering"],
                    "subjects": ["Mathematics", "Computer Science"],
                    "interests": ["Technology", "Programming", "Problem Solving"],
                    "strengths": ["Mathematics", "Computer Science"],
                    "careers": ["Technology", "Research"]
                },

                "Data Science": {
                    "groups": ["ICS", "Pre-Engineering"],
                    "subjects": ["Mathematics", "Computer Science", "Statistics"],
                    "interests": ["Technology", "Research", "Problem Solving"],
                    "strengths": ["Mathematics", "Computer Science"],
                    "careers": ["Technology", "Research"]
                },

                "Artificial Intelligence": {
                    "groups": ["ICS", "Pre-Engineering"],
                    "subjects": ["Mathematics", "Computer Science", "Physics"],
                    "interests": ["Technology", "Programming", "Research"],
                    "strengths": ["Mathematics", "Computer Science"],
                    "careers": ["Technology", "Research"]
                },

                "Software Engineering": {
                    "groups": ["ICS", "Pre-Engineering"],
                    "subjects": ["Mathematics", "Computer Science"],
                    "interests": ["Technology", "Programming", "Creativity"],
                    "strengths": ["Mathematics", "Computer Science"],
                    "careers": ["Technology"]
                },

                "Electrical Engineering": {
                    "groups": ["Pre-Engineering", "ICS"],
                    "subjects": ["Physics", "Mathematics"],
                    "interests": ["Technology", "Problem Solving"],
                    "strengths": ["Physics", "Mathematics"],
                    "careers": ["Engineering", "Technology"]
                },

                "Biotechnology": {
                    "groups": ["Pre-Medical"],
                    "subjects": ["Biology", "Chemistry"],
                    "interests": ["Research", "Science"],
                    "strengths": ["Biology", "Chemistry"],
                    "careers": ["Healthcare", "Research"]
                },

                "Psychology": {
                    "groups": ["Pre-Medical", "ICS", "FA", "I.Com", "Other"],
                    "subjects": ["Psychology", "Biology"],
                    "interests": ["Helping People", "Research"],
                    "strengths": ["Biology", "Communication"],
                    "careers": ["Healthcare", "Education"]
                },

                "Business Administration": {
                    "groups": ["I.Com", "ICS", "Pre-Engineering", "FA", "Other"],
                    "subjects": ["Business Studies", "Economics", "Mathematics"],
                    "interests": ["Business", "Management", "Creativity"],
                    "strengths": ["Business", "Communication"],
                    "careers": ["Business", "Entrepreneurship"]
                },

                "Economics": {
                    "groups": ["ICS", "I.Com", "FA", "Pre-Engineering", "Other"],
                    "subjects": ["Economics", "Mathematics"],
                    "interests": ["Research", "Problem Solving", "Business"],
                    "strengths": ["Mathematics", "Business"],
                    "careers": ["Business", "Research"]
                },

                "Doctor of Physical Therapy": {
                    "groups": ["Pre-Medical"],
                    "subjects": ["Biology", "Chemistry"],
                    "interests": ["Helping People", "Science"],
                    "strengths": ["Biology", "Chemistry"],
                    "careers": ["Healthcare"]
                },

                "Law": {
                    "groups": ["FA", "I.Com", "ICS", "Pre-Engineering", "Pre-Medical", "Other"],
                    "subjects": ["English"],
                    "interests": ["Communication", "Research"],
                    "strengths": ["Communication"],
                    "careers": ["Law"]
                },

                "Architecture": {
                    "groups": ["Pre-Engineering", "ICS", "Other"],
                    "subjects": ["Mathematics", "Physics"],
                    "interests": ["Creativity", "Design"],
                    "strengths": ["Mathematics", "Creativity"],
                    "careers": ["Creative Industries", "Engineering"]
                }
            }

            scores = {}

            for degree_name, details in degree_profiles.items():

                score = 0

                if group in details["groups"]:
                    score += 20

                score += (
                    len(set(subjects) & set(details["subjects"])) * 8
                )

                score += (
                    len(set(interests) & set(details["interests"])) * 8
                )

                score += (
                    len(set(strengths) & set(details["strengths"])) * 5
                )

                score += (
                    len(set(careers) & set(details["careers"])) * 8
                )

                scores[degree_name] = score

            ranked = sorted(
                scores.items(),
                key=lambda item: item[1],
                reverse=True
            )

            st.divider()
            st.header("🏆 Your Recommended Degrees")

            for index, (degree_name, score) in enumerate(
                ranked[:5], start=1
            ):

                st.subheader(f"{index}. {degree_name}")

                st.progress(min(score / 100, 1.0))

                st.write(
                    f"**Interest Match Score: {score}**"
                )

            st.caption(
                "These are preliminary interest-based suggestions, "
                "not admission predictions. Check university eligibility "
                "requirements separately."
            )
