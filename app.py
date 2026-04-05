import streamlit as st
import json
from datetime import datetime

# ---------------- DATA ----------------
version_float = 1.1

questions = [
    {"q": "I regularly attend campus events.", "opts": [("Never",0),("Rarely",1),("Sometimes",2),("Often",3),("Always",4)]},
    {"q": "I actively participate in university activities.", "opts": [("Never",0),("Rarely",1),("Sometimes",2),("Often",3),("Always",4)]},
    {"q": "I feel motivated to attend events.", "opts": [("Never",0),("Rarely",1),("Sometimes",2),("Often",3),("Always",4)]},
    {"q": "Campus events are important for student life.", "opts": [("Never",0),("Rarely",1),("Sometimes",2),("Often",3),("Always",4)]},
    {"q": "I dedicate enough time to studies.", "opts": [("Never",0),("Rarely",1),("Sometimes",2),("Often",3),("Always",4)]},
    {"q": "I complete academic tasks on time.", "opts": [("Never",0),("Rarely",1),("Sometimes",2),("Often",3),("Always",4)]},
    {"q": "I prioritize academics over social life.", "opts": [("Never",0),("Rarely",1),("Sometimes",2),("Often",3),("Always",4)]},
    {"q": "I manage academic workload well.", "opts": [("Never",0),("Rarely",1),("Sometimes",2),("Often",3),("Always",4)]},
    {"q": "I balance study and social life effectively.", "opts": [("Never",0),("Rarely",1),("Sometimes",2),("Often",3),("Always",4)]},
    {"q": "I feel I have a good balance.", "opts": [("Never",0),("Rarely",1),("Sometimes",2),("Often",3),("Always",4)]},
    {"q": "I struggle to balance both.", "opts": [("Never",0),("Rarely",1),("Sometimes",2),("Often",3),("Always",4)]},
    {"q": "I feel guilty when socializing.", "opts": [("Never",0),("Rarely",1),("Sometimes",2),("Often",3),("Always",4)]},
    {"q": "I feel stressed with academic workload.", "opts": [("Never",0),("Rarely",1),("Sometimes",2),("Often",3),("Always",4)]},
    {"q": "Attending events helps reduce my stress.", "opts": [("Never",0),("Rarely",1),("Sometimes",2),("Often",3),("Always",4)]},
    {"q": "I feel overwhelmed balancing both.", "opts": [("Never",0),("Rarely",1),("Sometimes",2),("Often",3),("Always",4)]},
    {"q": "I am satisfied with my lifestyle.", "opts": [("Never",0),("Rarely",1),("Sometimes",2),("Often",3),("Always",4)]}
]

psych_states = {
    "Very Low Social Engagement": (0, 20),
    "Low Balance": (21, 40),
    "Moderate Balance": (41, 60),
    "Good Balance": (61, 80),
    "Possible Overload": (81, 100)
}

descriptions = {
    "Very Low Social Engagement": "Low participation in campus life, possible isolation.",
    "Low Balance": "Limited balance between academic and social life.",
    "Moderate Balance": "Acceptable balance with occasional stress.",
    "Good Balance": "Healthy balance and good time management.",
    "Possible Overload": "Too much pressure or over-involvement causing stress."
}

reverse_questions = [6, 10, 11, 14]

# ---------------- FUNCTIONS ----------------
def validate_name(name):
    return name.strip() != "" and not any(c.isdigit() for c in name)

def validate_dob(dob):
    try:
        datetime.strptime(dob, "%Y-%m-%d")
        return True
    except:
        return False

def interpret_score(score):
    for state, (low, high) in psych_states.items():
        if low <= score <= high:
            return state
    return "Unknown"

# ---------------- UI ----------------
st.set_page_config(page_title="Campus Event Survey")

st.title("🎓 Campus Event Attendance Survey")
st.write("Evaluate your social-academic balance.")

# -------- USER INPUT --------
name = st.text_input("Given Name")
surname = st.text_input("Surname")
dob = st.text_input("Date of Birth (YYYY-MM-DD)")
sid = st.text_input("Student ID")

# -------- START --------
if st.button("Start Survey"):

    errors = []

    if not validate_name(name):
        errors.append("Invalid name")
    if not validate_name(surname):
        errors.append("Invalid surname")
    if not validate_dob(dob):
        errors.append("Invalid DOB format")
    if not sid.isdigit():
        errors.append("Student ID must be digits")

    if errors:
        for e in errors:
            st.error(e)
    else:
        st.success("Fill in the questionnaire below")

        answers = []
        total_score = 0

        for i, q in enumerate(questions):
            options = [opt[0] for opt in q["opts"]]

            choice = st.radio(f"Q{i+1}. {q['q']}", options, key=i)

            score = next(val for text, val in q["opts"] if text == choice)

            if i in reverse_questions:
                score = 4 - score

            total_score += score

            answers.append({
                "question": q["q"],
                "answer": choice,
                "score": score
            })

        result = interpret_score(total_score)

        st.subheader("✅ Result")
        st.write(f"Score: {total_score}")
        st.write(f"State: {result}")
        st.write(descriptions[result])

        record = {
            "name": name,
            "surname": surname,
            "dob": dob,
            "student_id": sid,
            "score": total_score,
            "result": result,
            "answers": answers,
            "version": version_float
        }

        json_data = json.dumps(record, indent=2)

        st.download_button("Download Result", json_data, file_name="result.json")