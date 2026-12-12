          
import streamlit as st

st.set_page_config(
    page_title="DegreeFinder",
    page_icon="🎓",
    layout="wide"
)

# ---------------- SIDEBAR NAVIGATION ----------------

st.sidebar.title("🎓 DegreeFinder")

page = st.sidebar.radio(
    "Navigate",
    ["Home", "Degree Recommendations", "University Explorer"]
)

# ---------------- HOME PAGE ----------------

if page == "Home":

    st.title("🎓 Welcome to DegreeFinder")
    st.subheader("Explore degrees and plan your educational journey")

    st.write(
        "DegreeFinder helps students explore suitable university degrees "
        "based on their academic background, strengths, interests and career preferences."
    )

    st.info(
        "Use the navigation menu on the left to open Degree Recommendations "
        "or explore universities. More features will be added step by step."
    )

# ---------------- UNIVERSITY EXPLORER ----------------

elif page == "University Explorer":

    st.title("🌍 University Explorer")

    st.write(
        "This section will help you explore universities in Pakistan and around "
        "the world, compare programmes, and review admission information."
    )

    st.info(
        "University information and filters will be added in the next development step."
    )

# ---------------- DEGREE RECOMMENDATIONS ----------------

else:

    st.title("🎓 DegreeFinder")
    st.subheader("Discover the Degree That Matches Your Future")

    st.write(
        "DegreeFinder helps students explore suitable university degrees "
        "based on their academic background, strengths, interests and career preferences."
    )

    st.info("Complete the questionnaire to explore your degree matches.")

    # ---------------- DEGREE DATABASE ----------------

    # These are example interest matches, not official admission criteria.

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
            "work": ["Working in a team", "Both independently and in a team"],
            "priorities": ["Helping society", "Job opportunities"]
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
            ["Pre-Engineering", "Pre-Medical", "ICS", "I.Com", "FA", "Other"]
        )

        st.subheader("2. Subject Interests")

        subjects = st.multiselect(
            "Which subjects do you enjoy?",
            ["Mathematics", "Physics", "Chemistry", "Biology",
             "Computer Science", "Statistics", "Business Studies",
             "Economics", "Psychology"]
        )

        strengths = st.multiselect(
            "Which subjects are you strongest in?",
            ["Mathematics", "Physics", "Chemistry", "Biology",
             "Computer Science", "Business Studies",
             "English and communication"]
        )

        st.subheader("3. Personal Interests")

        interests = st.multiselect(
            "What activities interest you?",
            ["Technology", "Problem Solving", "Programming",
             "Data Analysis", "Research", "Science",
             "Helping People", "Business", "Management", "Creativity"]
        )

        st.subheader("4. Learning Style")

        learning_style = st.radio(
            "How do you prefer learning?",
            ["Practical activities and experiments",
             "Reading and theoretical concepts",
             "Problem-solving exercises",
             "A mixture of everything"]
        )

        st.subheader("5. Work Preferences")

        work_style = st.radio(
            "What kind of work do you prefer?",
            ["Working independently",
             "Working in a team",
             "Both independently and in a team"]
        )

        st.subheader("6. Career Preferences")

        careers = st.multiselect(
            "Which career fields interest you?",
            ["Technology", "Healthcare", "Research",
             "Business", "Education", "Entrepreneurship"]
        )

        priorities = st.multiselect(
            "What matters most to you in a future career?",
            ["Job opportunities", "Creativity and innovation",
             "Helping society", "Research opportunities",
             "Entrepreneurship", "Financial independence"]
        )

        submitted = st.form_submit_button("Find My Recommended Degrees")

    # ---------------- RECOMMENDATION SYSTEM ----------------

    if submitted:

        if matric_obtained > matric_total or inter_obtained > inter_total:

            st.error("Obtained marks cannot exceed total marks.")

        elif matric_obtained == 0 or inter_obtained == 0:

            st.error("Please enter valid academic marks.")

        elif not subjects or not strengths or not interests or not careers or not priorities:

            st.warning(
                "Please complete all subject, strength, interest and career sections."
            )

        else:

            matric_percentage = (matric_obtained / matric_total) * 100
            inter_percentage = (inter_obtained / inter_total) * 100

            st.divider()
            st.header("📊 Your Academic Summary")

            col1, col2 = st.columns(2)

            col1.metric("Matric Percentage", f"{matric_percentage:.2f}%")
            col2.metric("Intermediate Percentage", f"{inter_percentage:.2f}%")

            # Each category contributes a fixed maximum to the score.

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

                    st.progress(score / 100)

                    st.write(f"**Interest Match Score: {score}/100**")

                    if match_reasons[degree]:

                        st.write(
                            "Recommended because it matches "
                            + ", ".join(match_reasons[degree]) + "."
                        )

                    recommendations += 1

            if recommendations == 0:

                st.warning(
                    "No strong matches were found. Try exploring "
                    "different subjects and career interests."
                )

            st.caption(
                "Disclaimer: These are preliminary interest-based matches, "
                "not guaranteed admission results or professional career advice. "
                "Admission eligibility must be checked separately with each university."
            )
