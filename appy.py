import streamlit as st

st.set_page_config(
    page_title="DegreeFinder",
    page_icon="🎓",
    layout="wide"
)

# ---------------- HOME PAGE ----------------

st.title("🎓 DegreeFinder")
st.subheader("Discover the Degree That Matches Your Future")

st.write(
    "DegreeFinder helps students choose suitable university "
    "degrees based on their academic performance, interests "
    "and career preferences."
)

st.info("Complete the questionnaire to discover your suitable degrees.")

# ---------------- DEGREE DATABASE ----------------

degrees = {
    "Computer Science": {
        "groups": ["ICS", "Pre-Engineering"],
        "subjects": ["Computer Science", "Mathematics"],
        "interests": ["Technology", "Problem Solving", "Programming"],
        "careers": ["Technology", "Research"]
    },

    "Data Science": {
        "groups": ["ICS", "Pre-Engineering"],
        "subjects": ["Mathematics", "Computer Science", "Statistics"],
        "interests": ["Technology", "Problem Solving", "Data Analysis"],
        "careers": ["Technology", "Research"]
    },

    "Artificial Intelligence": {
        "groups": ["ICS", "Pre-Engineering"],
        "subjects": ["Mathematics", "Computer Science", "Physics"],
        "interests": ["Technology", "Problem Solving", "Research"],
        "careers": ["Technology", "Research"]
    },

    "Software Engineering": {
        "groups": ["ICS", "Pre-Engineering"],
        "subjects": ["Computer Science", "Mathematics"],
        "interests": ["Technology", "Programming", "Creativity"],
        "careers": ["Technology"]
    },

    "Electrical Engineering": {
        "groups": ["Pre-Engineering", "ICS"],
        "subjects": ["Physics", "Mathematics"],
        "interests": ["Technology", "Problem Solving"],
        "careers": ["Technology", "Research"]
    },

    "Biotechnology": {
        "groups": ["Pre-Medical"],
        "subjects": ["Biology", "Chemistry"],
        "interests": ["Research", "Science"],
        "careers": ["Healthcare", "Research"]
    },

    "Psychology": {
        "groups": ["Pre-Medical", "ICS", "FA", "I.Com", "Other"],
        "subjects": ["Psychology", "Biology"],
        "interests": ["Helping People", "Research"],
        "careers": ["Healthcare", "Education"]
    },

    "Business Administration": {
        "groups": ["I.Com", "ICS", "Pre-Engineering", "FA", "Other"],
        "subjects": ["Business Studies", "Economics", "Mathematics"],
        "interests": ["Business", "Management", "Creativity"],
        "careers": ["Business", "Entrepreneurship"]
    },

    "Economics": {
        "groups": ["ICS", "I.Com", "FA", "Pre-Engineering", "Other"],
        "subjects": ["Economics", "Mathematics"],
        "interests": ["Research", "Problem Solving", "Business"],
        "careers": ["Business", "Research"]
    },

    "Doctor of Physical Therapy": {
        "groups": ["Pre-Medical"],
        "subjects": ["Biology", "Chemistry"],
        "interests": ["Helping People", "Science"],
        "careers": ["Healthcare"]
    }
}

# ---------------- QUESTIONNAIRE ----------------

st.header("📝 Student Information")

with st.form("student_form"):

    st.subheader("1. Academic Information")

    name = st.text_input("Enter your name")

    matric_total = st.number_input(
        "Matric total marks",
        min_value=1,
        value=1100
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
        ["Pre-Engineering", "Pre-Medical", "ICS",
         "I.Com", "FA", "Other"]
    )

    st.subheader("2. Subject Interests")

    subjects = st.multiselect(
        "Which subjects do you enjoy?",
        ["Mathematics", "Physics", "Chemistry",
         "Biology", "Computer Science", "Statistics",
         "Business Studies", "Economics", "Psychology"]
    )

    st.subheader("3. Personal Interests")

    interests = st.multiselect(
        "What activities interest you?",
        ["Technology", "Problem Solving", "Programming",
         "Data Analysis", "Research", "Science",
         "Helping People", "Business", "Management",
         "Creativity"]
    )

    st.subheader("4. Career Preferences")

    careers = st.multiselect(
        "Which career fields interest you?",
        ["Technology", "Healthcare", "Research",
         "Business", "Education", "Entrepreneurship"]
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

    elif not subjects or not interests or not careers:
        st.warning("Please answer all interest sections.")

    else:

        matric_percentage = (matric_obtained / matric_total) * 100
        inter_percentage = (inter_obtained / inter_total) * 100

        st.divider()
        st.header("📊 Your Academic Summary")

        col1, col2 = st.columns(2)

        col1.metric("Matric Percentage", f"{matric_percentage:.2f}%")
        col2.metric("Intermediate Percentage", f"{inter_percentage:.2f}%")

        scores = {}

        for degree, details in degrees.items():

            score = 0

            if group in details["groups"]:
                score += 20

            for subject in subjects:
                if subject in details["subjects"]:
                    score += 10

            for interest in interests:
                if interest in details["interests"]:
                    score += 10

            for career in careers:
                if career in details["careers"]:
                    score += 10

            scores[degree] = score

        ranked_degrees = sorted(
            scores.items(),
            key=lambda item: item[1],
            reverse=True
        )

        st.header("🏆 Your Top Degree Recommendations")

        recommendations = 0

        for degree, score in ranked_degrees:

            if score > 0 and recommendations < 5:

                st.subheader(f"{recommendations + 1}. {degree}")

                st.progress(min(score / 100, 1.0))

                st.write(f"**Suitability Score: {score}/100**")

                st.write(
                    "This degree matches some of your academic "
                    "background, subjects, interests and career preferences."
                )

                recommendations += 1

        if recommendations == 0:
            st.warning(
                "No strong matches were found. Try exploring "
                "different subjects and career interests."
            )

        st.caption(
            "Disclaimer: These are preliminary interest-based "
            "recommendations, not guaranteed admission results. "
            "Check university eligibility requirements separately."
        )
