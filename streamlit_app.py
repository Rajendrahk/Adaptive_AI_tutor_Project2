import streamlit as st

from api_client import (
    ask_question,
    generate_quiz,
    study_plan,
    progress,
    submit_quiz
)

from styles import PAGE_STYLE

st.set_page_config(
    page_title="AdaptiveAI Tutor:Personalized Learning Agent",
    layout="wide"
)

st.markdown(PAGE_STYLE, unsafe_allow_html=True)

st.title("🎓 AdaptiveAI Tutor:Personalized Learning Agent")
# -------------------------------
# Session State Initialization
# -------------------------------

if "quiz_result" not in st.session_state:
    st.session_state.quiz_result = None

if "quiz_topic" not in st.session_state:
    st.session_state.quiz_topic = ""

if "quiz_score" not in st.session_state:
    st.session_state.quiz_score = None

student_id = st.sidebar.text_input(
    "Student ID",
    value="S001"
)

page = st.sidebar.radio(
    "Menu",
    [
        "Tutor",
        "Quiz",
        "Study Plan",
        "Progress"
    ]
)

# -------------------------------
# Tutor
# -------------------------------

if page == "Tutor":

    st.header("Ask AI Tutor")

    question = st.text_area(
        "Enter your question"
    )

    if st.button("Ask"):

        with st.spinner("Thinking..."):

            response = ask_question(
                student_id,
                question
            )

        st.success("Answer")

        st.write(response)

# -------------------------------
# Quiz
# -------------------------------

elif page == "Quiz":

    topic = st.text_input(
        "Topic",
        value=st.session_state.quiz_topic
    )

    previous_score = st.slider(
        "Previous Score",
        0,
        100,
        50
    )

    # -----------------------
    # Generate Quiz
    # -----------------------

    if st.button("Generate Quiz"):

        with st.spinner("Generating Quiz..."):

            result = generate_quiz(
                student_id,
                topic,
                previous_score
            )

        if "error" in result:
            st.error(result["error"])

        else:

            st.session_state.quiz_result = result
            st.session_state.quiz_topic = topic
            st.session_state.quiz_score = None

    # -----------------------
    # Display Quiz
    # -----------------------

    if st.session_state.quiz_result is not None:

        questions = st.session_state.quiz_result["questions"]

        st.divider()

        st.subheader("Answer the Questions")

        for i, q in enumerate(questions):

            st.markdown(f"### Question {i+1}")

            st.write(q["question"])

            st.radio(
                "Select an answer",
                q["options"],
                key=f"q{i}"
            )
        
        if st.button("Submit Quiz"):
            
            score = 0
            
            for i, q in enumerate(questions):
                
                if st.session_state[f"q{i}"] == q["answer"]:
                    score += 1
                    
            st.session_state.quiz_score = score

            # Convert to percentage
            # 
            percentage = (score / len(questions)) * 100

            # Identify weak topics
            # 
            weak_topics = []
            
            if percentage < 60:
                weak_topics.append(topic)

            # Save quiz result to database
            # 
            submit_quiz(
                student_id=student_id,
                topic=topic,
                score=percentage,
                total_questions=len(questions),
                weak_topics=weak_topics
            )
            
            st.success(f"Your Score: {score}/{len(questions)}")
            
        # -----------------------
        # Display Score
        # -----------------------

        if st.session_state.quiz_score is not None:

            st.success(
                f"Your Score: {st.session_state.quiz_score}/{len(questions)}"
            )

# -------------------------------
# Study Plan
# -------------------------------

elif page == "Study Plan":

    topic = st.text_input(
        "Topic"
    )

    if st.button("Generate Plan"):

        result = study_plan(
            student_id,
            topic
        )

        st.write(result["study_plan"])

# -------------------------------
# Progress
# -------------------------------

else:

    result = progress(student_id)

    st.metric(
        "Average Score",
        result["average_score"]
    )

    st.metric(
        "Quizzes",
        result["total_quizzes"]
    )

    st.subheader("Weak Topics")

    if result["weak_topics"]:

        for topic in result["weak_topics"]:
            st.write("•", topic)

    else:
        st.success("No weak topics.")