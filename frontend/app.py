import streamlit as st
import requests
import pandas as pd
import plotly.express as px

st.title("🎯 AI Interview Copilot")

if "questions" not in st.session_state:
    st.session_state.questions = []

if "current_question" not in st.session_state:
    st.session_state.current_question = 0

if "scores" not in st.session_state:
    st.session_state.scores = []

role = st.selectbox(
    "Select Role",
    [
        "python",
        "machine_learning",
        "data_science"
    ]
)

if st.button("Start Interview"):

    response = requests.get(
        f"http://127.0.0.1:8000/interview/{role}"
    )

    st.session_state.questions = response.json()

    st.session_state.current_question = 0

    st.session_state.scores = []

if len(st.session_state.questions) > 0:

    current = st.session_state.current_question

    if current < len(st.session_state.questions):

        question_data = (
            st.session_state.questions[current]
        )

        st.subheader(
            question_data["question"]
        )

        user_answer = st.text_area(
            "Your Answer"
        )

        if st.button("Submit Answer"):

            result = requests.post(
                "http://127.0.0.1:8000/evaluate",
                json={
                    "user_answer": user_answer,
                    "expected_answer":
                    question_data["answer"]
                }
            )
            
            score = result.json()["score"]
            st.success(
                 f"Score: {score:.2f}%"
                 )
            if score >= 90:
                st.success("Excellent Answer")

            elif score >= 70:
                st.info("Good Answer")

            else:
                st.warning("Needs Improvement")

            st.session_state.scores.append(
                score
            )

        if st.button("Next Question"):

            st.session_state.current_question += 1

            st.rerun()

    else:
        average_score = sum(
            st.session_state.scores
            ) / len(
                st.session_state.scores)
        st.success(
            f"Interview Completed! Final Score: {average_score:.2f}%"
            )
        report_url = (
            f"http://127.0.0.1:8000/"
            f"download-report/{role}/{average_score}"
        )

        st.markdown(
            f"[📄 Download Interview Report]({report_url})"
        )
        response = requests.post(
            "http://127.0.0.1:8000/save-result",
            json={
                "role": role,
                "score": average_score
                }
            )
        if response.status_code == 200:
            st.info("Result Saved Successfully")

st.markdown("---")

if st.button("View History"):

    results = requests.get(
        "http://127.0.0.1:8000/results"
    )

    data = results.json()

    if len(data) > 0:

        df = pd.DataFrame(data)

        st.subheader("Interview History")

        st.dataframe(df)

        fig = px.line(
            df,
            y="score",
            title="Interview Performance"
        )

        st.plotly_chart(fig)