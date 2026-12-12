
import streamlit as st

st.set_page_config(
    page_title="DegreeFinder",
    page_icon="🎓",
    layout="wide"
)

# =====================================================
# SIDEBAR NAVIGATION
# =====================================================

st.sidebar.title("🎓 DegreeFinder")

page = st.sidebar.radio(
    "Navigate",
    [
        "Home",
        "Degree Recommendations",
        "University Explorer"
    ]
)

# =====================================================
# HOME PAGE
# =====================================================

if page == "Home":

    st.title("🎓 Welcome to DegreeFinder")

    st.subheader("Discover the Degree That Matches Your Future")

    st.write(
        "DegreeFinder helps students explore suitable university "
        "degrees based on their academic background, strengths, "
        "interests and career preferences."
    )

    st.info(
        "Use the navigation menu to find degree recommendations "
        "or explore universities around the world."
    )

    st.header("What You Can Explore")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("🎯 Degree Recommendations")
        st.write(
            "Discover degrees that match your academic background "
            "and personal interests."
        )

    with col2:
        st.subheader("🌍 University Explorer")
        st.write(
            "Explore universities, their programmes and official websites."
        )

# =====================================================
# UNIVERSITY EXPLORER
# =====================================================

elif page == "University Explorer":

    st.title("🌍 University Explorer")

    st.write(
        "Explore universities and discover programmes "
        "around the world."
    )

    # ---------------- UNIVERSITY DATABASE ----------------

    universities = [

        {
            "name": "University of Engineering and Technology (UET)",
            "country": "Pakistan",
            "city": "Lahore",
            "programs": [
                {
                    "name": "BS Data Science",
                    "level": "Bachelor's",
                    "field": "Data Science"
                },
                {
                    "name": "BS Computer Science",
                    "level": "Bachelor's",
                    "field": "Computer Science"
                },
                {
                    "name": "BS Artificial Intelligence",
                    "level": "Bachelor's",
                    "field": "Artificial Intelligence"
                },
                {
                    "name": "BS Software Engineering",
                    "level": "Bachelor's",
                    "field": "Software Engineering"
                }
            ],
            "website": "https://www.uet.edu.pk/",
            "description": "A public engineering university in Lahore."
        },

        {
            "name": "FAST National University (FAST-NUCES)",
            "country": "Pakistan",
            "city": "Multiple cities",
            "programs": [
                {
                    "name": "BS Data Science",
                    "level": "Bachelor's",
                    "field": "Data Science"
                },
                {
                    "name": "BS Computer Science",
                    "level": "Bachelor's",
                    "field": "Computer Science"
                },
                {
                    "name": "BS Artificial Intelligence",
                    "level": "Bachelor's",
                    "field": "Artificial Intelligence"
                },
                {
                    "name": "MS Data Science",
                    "level": "Master's",
                    "field": "Data Science"
                },
                {
                    "name": "MS Computer Science",
                    "level": "Master's",
                    "field": "Computer Science"
                }
            ],
            "website": "https://www.nu.edu.pk/",
            "description": "A university offering computing, engineering and business programmes."
        },

        {
            "name": "COMSATS University Islamabad",
            "country": "Pakistan",
            "city": "Islamabad and other campuses",
            "programs": [
                {
                    "name": "BS Computer Science",
                    "level": "Bachelor's",
                    "field": "Computer Science"
                },
                {
                    "name": "BS Artificial Intelligence",
                    "level": "Bachelor's",
                    "field": "Artificial Intelligence"
                },
                {
                    "name": "BS Software Engineering",
                    "level": "Bachelor's",
                    "field": "Software Engineering"
                },
                {
                    "name": "MS Computer Science",
                    "level": "Master's",
                    "field": "Computer Science"
                },
                {
                    "name": "MS Cyber Security",
                    "level": "Master's",
                    "field": "Cyber Security"
                }
            ],
            "website": "https://www.comsats.edu.pk/",
            "description": "A university with undergraduate and graduate programmes."
        },

        {
            "name": "University of the Punjab",
            "country": "Pakistan",
            "city": "Lahore",
            "programs": [
                {
                    "name": "BS Data Science",
                    "level": "Bachelor's",
                    "field": "Data Science"
                },
                {
                    "name": "BS Computer Science",
                    "level": "Bachelor's",
                    "field": "Computer Science"
                },
                {
                    "name": "BS Artificial Intelligence",
                    "level": "Bachelor's",
                    "field": "Artificial Intelligence"
                },
                {
                    "name": "MS Data Science",
                    "level": "Master's",
                    "field": "Data Science"
                }
            ],
            "website": "https://www.pu.edu.pk/",
            "description": "A public university located in Lahore."
        }

    ]

    # ---------------- FILTERS ----------------

    st.header("🔎 Find Universities")

    countries = ["All countries"]

    for university in universities:

        if university["country"] not in countries:
            countries.append(university["country"])

    col1, col2, col3 = st.columns(3)

    with col1:

        selected_country = st.selectbox(
            "Select Country",
            countries
        )

    with col2:

        selected_level = st.selectbox(
            "Degree Level",
            [
                "All levels",
                "Bachelor's",
                "Master's",
                "Doctoral"
            ]
        )

    with col3:

        selected_field = st.selectbox(
            "Field of Study",
            [
                "All fields",
                "Data Science",
                "Computer Science",
                "Artificial Intelligence",
                "Software Engineering",
                "Cyber Security"
            ]
        )

    search_name = st.text_input(
        "Search University by Name"
    )

    st.divider()

    # ---------------- DISPLAY RESULTS ----------------

    results_found = 0

    for university in universities:

        if selected_country != "All countries":

            if university["country"] != selected_country:
                continue

        if search_name:

            if search_name.lower() not in university["name"].lower():
                continue

        matching_programs = []

        for program in university["programs"]:

            level_match = (
                selected_level == "All levels"
                or program["level"] == selected_level
            )

            field_match = (
                selected_field == "All fields"
                or program["field"] == selected_field
            )

            if level_match and field_match:
                matching_programs.append(program)

        if not matching_programs:
            continue

        results_found += 1

        with st.expander("🎓 " + university["name"]):

            st.write("**Country:**", university["country"])

            st.write("**City / Campus:**", university["city"])

            st.write("**About:**", university["description"])

            st.subheader("Available Programmes")

            for program in matching_programs:

                st.write(
                    "• " + program["name"]
                    + " — " + program["level"]
                )

            st.markdown(
                f"[Visit Official University Website]({university['website']})"
            )

    if results_found == 0:

        st.warning(
            "No universities found. Try changing your filters."
        )

    st.divider()

    st.caption(
        "This is an initial university database. Programme availability "
        "may vary by campus and admission year. Always verify information "
        "through official university websites."
    )

# =====================================================
# DEGREE RECOMMENDATIONS
# =====================================================

else:

    st.title("🎓 DegreeFinder")

    st.subheader("Discover the Degree That Matches Your Future")

    st.write(
        "Complete the questionnaire to explore degrees "
        "that match your interests and strengths."
    )

    # ---------------- DEGREE DATABASE ----------------

    degrees = {

        "Computer Science": {
            "groups": ["ICS", "Pre-Engineering"],
            "subjects": ["Computer Science", "Mathematics"],
            "interests": ["Technology", "Problem Solving", "Programming"],
            "careers": ["Technology", "Research"],
            "strengths": ["Mathematics", "Computer Science"],
            "learning": [
                "Problem-solving exercises",
                "A mixture of everything"
            ],
            "work": [
                "Both independently and in a team",
                "Working independently"
            ],
            "priorities": [
                "Job opportunities",
                "Creativity and innovation"
            ]
        },

        "Data Science": {
            "groups": ["ICS", "Pre-Engineering"],
            "subjects": ["Mathematics", "Computer Science", "Statistics"],
            "interests": ["Technology", "Problem Solving", "Data Analysis"],
            "careers": ["Technology", "Research"],
            "strengths": ["Mathematics", "Computer Science"],
            "learning": [
                "Problem-solving exercises",
                "A mixture of everything"
            ],
            "work": [
                "Both independently and in a team",
                "Working independently"
            ],
            "priorities": [
                "Job opportunities",
                "Research opportunities"
            ]
        },

        "Artificial Intelligence": {
            "groups": ["ICS", "Pre-Engineering"],
            "subjects": ["Mathematics", "Computer Science", "Physics"],
            "interests": ["Technology", "Problem Solving", "Research"],
            "careers": ["Technology", "Research"],
            "strengths": ["Mathematics", "Computer Science", "Physics"],
            "learning": [
                "Problem-solving exercises",
                "A mixture of everything"
            ],
            "work": ["Both independently and in a team"],
            "priorities": [
                "Creativity and innovation",
                "Research opportunities"
            ]
        },

        "Software Engineering": {
            "groups": ["ICS", "Pre-Engineering"],
            "subjects": ["Computer Science", "Mathematics"],
            "interests": ["Technology", "Programming", "Creativity"],
            "careers": ["Technology"],
            "strengths": ["Mathematics", "Computer Science"],
            "learning": [
                "Practical activities and experiments",
                "Problem-solving exercises"
            ],
            "work": ["Both independently and in a team"],
            "priorities": [
                "Job opportunities",
                "Creativity and innovation"
            ]
        },

        "Electrical Engineering": {
            "groups": ["Pre-Engineering", "ICS"],
            "subjects": ["Physics", "Mathematics"],
            "interests": ["Technology", "Problem Solving"],
            "careers": ["Technology", "Research"],
            "strengths": ["Physics", "Mathematics"],
            "learning": [
                "Practical activities and experiments",
                "Problem-solving exercises"
            ],
            "work": ["Both independently and in a team"],
            "priorities": [
                "Job opportunities",
                "Creativity and innovation"
            ]
        },

        "Biotechnology": {
            "groups": ["Pre-Medical"],
            "subjects": ["Biology", "Chemistry"],
            "interests": ["Research", "Science"],
            "careers": ["Healthcare", "Research"],
            "strengths": ["Biology", "Chemistry"],
            "learning": [
                "Practical activities and experiments",
                "Reading and theoretical concepts"
            ],
            "work": ["Both independently and in a team"],
            "priorities": [
                "Research opportunities",
                "Helping society"
            ]
        },

        "Psychology": {
            "groups": ["Pre-Medical", "ICS", "FA", "I.Com", "Other"],
            "subjects": ["Psychology", "Biology"],
            "interests": ["Helping People", "Research"],
            "careers": ["Healthcare", "Education"],
            "strengths": ["Biology", "English and communication"],
            "learning": [
                "Reading and theoretical concepts",
                "A mixture of everything"
            ],
            "work": [
                "Working in a team",
                "Both independently and in a team"
            ],
            "priorities": [
                "Helping society",
                "Research opportunities"
            ]
        },

        "Business Administration": {
            "groups": ["I.Com", "ICS", "Pre-Engineering", "FA", "Other"],
            "subjects": ["Business Studies", "Economics", "Mathematics"],
            "interests": ["Business", "Management", "Creativity"],
            "careers": ["Business", "Entrepreneurship"],
            "strengths": [
                "Business Studies",
                "Mathematics",
                "English and communication"
            ],
            "learning": [
                "Practical activities and experiments",
                "A mixture of everything"
            ],
            "work": [
                "Working in a team",
                "Both independently and in a team"
            ],
            "priorities": [
                "Entrepreneurship",
                "Financial independence",
                "Job opportunities"
            ]
        },

        "Economics": {
            "groups": ["ICS", "I.Com", "FA", "Pre-Engineering", "Other"],
            "subjects": ["Economics", "Mathematics"],
            "interests": ["Research", "Problem Solving", "Business"],
            "careers": ["Business", "Research"],
            "strengths": ["Mathematics", "Business Studies"],
            "learning": [
                "Reading and theoretical concepts",
                "Problem-solving exercises"
            ],
            "work": [
                "Working independently",
                "Both independently and in a team"
            ],
            "priorities": [
                "Research opportunities",
                "Financial independence"
            ]
        },

        "Doctor of Physical Therapy": {
            "groups": ["Pre-Medical"],
            "subjects": ["Biology", "Chemistry"],
            "interests": ["Helping People", "Science"],
            "careers": ["Healthcare"],
            "strengths": ["Biology", "Chemistry"],
            "learning": [
                "Practical activities and experiments",
                "A mixture of everything"
            ],
            "work": ["Both independently and in a team"],
            "priorities": [
                "Helping society",
                "Job opportunities"
            ]
        }

    }

    # ---------------- STUDENT QUESTIONNAIRE ----------------

    st.header("📝 Student Information")

    with st.form("student_form"):

        st.subheader("1. Academic Information")

        name = st.text_input("Enter your name")

        matric_total = st.number_input(
            "Matric total marks",
            min_value=1,
            value=1200
        )

        matric_obtained = st.number_input(
            "Matric obtained marks",
            min_value=0,
            max_value=int(matric_total),
            value=900
        )

        inter_total = st.number_input(
            "Intermediate total marks",
            min_value=1,
            value=1200
        )

        inter_obtained = st.number_input(
            "Intermediate obtained marks",
            min_value=0,
            max_value=int(inter_total),
            value=950
        )

        group = st.selectbox(
            "Select your Intermediate group",
            [
                "Pre-Engineering",
                "Pre-Medical",
                "ICS",
                "I.Com",
                "FA",
                "Other"
            ]
        )

        st.subheader("2. Subject Interests")

        subjects = st.multiselect(
            "Which subjects do you enjoy?",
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
            "Which subjects are you strongest in?",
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

        st.subheader("3. Personal Interests")

        interests = st.multiselect(
            "What activities interest you?",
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

        st.subheader("4. Learning Style")

        learning_style = st.radio(
            "How do you prefer learning?",
            [
                "Practical activities and experiments",
                "Reading and theoretical concepts",
                "Problem-solving exercises",
                "A mixture of everything"
            ]
        )

        st.subheader("5. Work Preferences")

        work_style = st.radio(
            "What kind of work do you prefer?",
            [
                "Working independently",
                "Working in a team",
                "Both independently and in a team"
            ]
        )

        st.subheader("6. Career Preferences")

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
            "What matters most to you in a future career?",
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

    # ---------------- RECOMMENDATION SYSTEM ----------------

    if submitted:

        if matric_obtained > matric_total or inter_obtained > inter_total:

            st.error("Obtained marks cannot exceed total marks.")

        elif matric_obtained == 0 or inter_obtained == 0:

            st.error("Please enter valid academic marks.")

        elif (
            not subjects
            or not strengths
            or not interests
            or not careers
            or not priorities
        ):

            st.warning(
                "Please complete all subject, strength, interest "
                "and career sections."
            )

        else:

            matric_percentage = (
                matric_obtained / matric_total
            ) * 100

            inter_percentage = (
                inter_obtained / inter_total
            ) * 100

            st.divider()

            st.header("📊 Your Academic Summary")

            col1, col2 = st.columns(2)

            col1.metric(
                "Matric Percentage",
                f"{matric_percentage:.2f}%"
            )

            col2.metric(
                "Intermediate Percentage",
                f"{inter_percentage:.2f}%"
            )

            # ---------------- WEIGHTS ----------------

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
            match_reasons = {}

            # ---------------- CALCULATE SCORES ----------------

            for degree, details in degrees.items():

                score = 0
                reasons = []

                if group in details["groups"]:

                    score += weights["group"]
                    reasons.append("your Intermediate group")

                matched_subjects = [
                    subject for subject in subjects
                    if subject in details["subjects"]
                ]

                if matched_subjects:

                    score += weights["subjects"] * (
                        len(matched_subjects) / len(subjects)
                    )

                    reasons.append("your subject interests")

                matched_strengths = [
                    strength for strength in strengths
                    if strength in details["strengths"]
                ]

                if matched_strengths:

                    score += weights["strengths"] * (
                        len(matched_strengths) / len(strengths)
                    )

                    reasons.append("your academic strengths")

                matched_interests = [
                    interest for interest in interests
                    if interest in details["interests"]
                ]

                if matched_interests:

                    score += weights["interests"] * (
                        len(matched_interests) / len(interests)
                    )

                    reasons.append("your personal interests")

                if learning_style in details["learning"]:

                    score += weights["learning"]
                    reasons.append("your preferred learning style")

                if work_style in details["work"]:

                    score += weights["work"]
                    reasons.append("your work preference")

                matched_careers = [
                    career for career in careers
                    if career in details["careers"]
                ]

                if matched_careers:

                    score += weights["careers"] * (
                        len(matched_careers) / len(careers)
                    )

                    reasons.append("your career interests")

                matched_priorities = [
                    priority for priority in priorities
                    if priority in details["priorities"]
                ]

                if matched_priorities:

                    score += weights["priorities"] * (
                        len(matched_priorities) / len(priorities)
                    )

                    reasons.append("your future career priorities")

                scores[degree] = round(score)

                match_reasons[degree] = reasons

            # ---------------- RANK DEGREES ----------------

            ranked_degrees = sorted(
                scores.items(),
                key=lambda item: item[1],
                reverse=True
            )

            st.header("🏆 Your Top Degree Recommendations")

            recommendations = 0

            for degree, score in ranked_degrees:

                if score > 0 and recommendations < 5:

                    st.subheader(
                        f"{recommendations + 1}. {degree}"
                    )

                    st.progress(score / 100)

                    st.write(
                        f"**Interest Match Score: {score}/100**"
                    )

                    if match_reasons[degree]:

                        st.write(
                            "Recommended because it matches "
                            + ", ".join(match_reasons[degree])
                            + "."
                        )

                    recommendations += 1

            if recommendations == 0:

                st.warning(
                    "No strong matches were found. Try exploring "
                    "different subjects and career interests."
                )

            st.caption(
                "Disclaimer: These are preliminary interest-based matches, "
                "not guaranteed admission results. University admission "
                "eligibility must be checked separately."
            )
          

    
           
        
      
       

   

 
       

           

