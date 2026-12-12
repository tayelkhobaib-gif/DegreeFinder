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

     

   

      
            

           
              
