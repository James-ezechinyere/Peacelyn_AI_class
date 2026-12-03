import csv
import io
import uuid
import streamlit as st
from config import EXAM_CLASSES
from database import DatabaseService
from exam_questions import EXAM_QUESTION_POOL, get_random_exam_questions

st.set_page_config(
    page_title="AI & Prompt Engineering Exam (JS1–SS2)",
    page_icon="📝",
    layout="wide"
)

db = DatabaseService()

QUESTIONS_PER_EXAM = 20

# Session State Initialization
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False
if "student_name" not in st.session_state:
    st.session_state.student_name = ""
if "grade_class" not in st.session_state:
    st.session_state.grade_class = "JS1 (Grade 7)"
if "exam_questions" not in st.session_state:
    st.session_state.exam_questions = []
if "exam_submitted" not in st.session_state:
    st.session_state.exam_submitted = False
if "exam_result" not in st.session_state:
    st.session_state.exam_result = None


def build_scores_csv(submissions: list[dict]) -> str:
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["Student Name", "Class", "Score", "Total Questions", "Percentage (%)", "Submitted At"])
    for row in submissions:
        writer.writerow([
            row.get("student_name", ""),
            row.get("grade_class", ""),
            row.get("score", 0),
            row.get("total_questions", QUESTIONS_PER_EXAM),
            row.get("percentage", 0),
            str(row.get("submitted_at", ""))[:19],
        ])
    return output.getvalue()


# ==========================================
# 1. STUDENT SIGN-IN SCREEN
# ==========================================
if not st.session_state.authenticated:
    st.title("📝 AI & Prompt Engineering Exam")
    st.markdown(
        f"**Classes:** `JS1` – `SS2`  |  **Question Bank:** `{len(EXAM_QUESTION_POOL)}` easy questions  |  "
        f"**Your Exam:** `{QUESTIONS_PER_EXAM}` random questions"
    )

    with st.form("exam_login_form"):
        name_input = st.text_input("Enter Your Full Name:")
        grade_input = st.selectbox("Select Your Class:", list(EXAM_CLASSES.keys()))
        start_btn = st.form_submit_button("Start Exam 🚀", type="primary")

        if start_btn:
            cleaned_name = name_input.strip()
            if len(cleaned_name) >= 2:
                session_seed = f"{cleaned_name}|{grade_input}|{uuid.uuid4()}"
                st.session_state.student_name = cleaned_name
                st.session_state.grade_class = grade_input
                st.session_state.exam_questions = get_random_exam_questions(
                    count=QUESTIONS_PER_EXAM,
                    seed_key=session_seed
                )
                st.session_state.authenticated = True
                st.session_state.exam_submitted = False
                st.session_state.exam_result = None
                db.authenticate_student(cleaned_name, grade_input)
                st.rerun()
            else:
                st.warning("Please enter your full name to begin.")

# ==========================================
# 2. ACTIVE EXAM & RESULTS WORKSPACE
# ==========================================
else:
    student_name = st.session_state.student_name
    grade_class = st.session_state.grade_class
    questions = st.session_state.exam_questions

    st.sidebar.title("🎓 Student Info")
    st.sidebar.markdown(f"**Name:** {student_name}")
    st.sidebar.markdown(f"**Class:** `{grade_class}`")
    st.sidebar.markdown(f"**Questions:** `{len(questions)}` (random from `{len(EXAM_QUESTION_POOL)}`)")

    if st.sidebar.button("🚪 Exit / Next Student", use_container_width=True):
        st.session_state.authenticated = False
        st.session_state.exam_questions = []
        st.session_state.exam_submitted = False
        st.session_state.exam_result = None
        st.rerun()

    st.title(f"📝 AI & Prompt Engineering Exam — {grade_class}")
    st.caption(
        f"You have **{len(questions)}** easy questions. "
        "Answer every question, then click **Submit Exam** Goodluck ✅."
    )

    # --- SHOW GRADED REPORT AFTER SUBMISSION ---
    if st.session_state.exam_submitted and st.session_state.exam_result:
        res = st.session_state.exam_result
        score = res["score"]
        total = res["total"]
        pct = round((score / total) * 100, 1) if total else 0.0

        if pct >= 75:
            st.success(f"🎉 Great job, **{student_name}**! You scored **{score} / {total} ({pct}%)**.")
        elif pct >= 50:
            st.info(f"👍 Good effort, **{student_name}**! You scored **{score} / {total} ({pct}%)**.")
        else:
            st.warning(f"📘 Keep practicing, **{student_name}**! You scored **{score} / {total} ({pct}%)**.")

        st.markdown("### 📋 Answer Review")
        for idx, item in enumerate(res["breakdown"], start=1):
            with st.container(border=True):
                if item["is_correct"]:
                    st.markdown(f"**Q{idx}. {item['question']}** — ✅ Correct")
                    st.markdown(f"Your Answer: `{item['selected']}`")
                else:
                    st.markdown(f"**Q{idx}. {item['question']}** — ❌ Incorrect")
                    st.markdown(f"Your Answer: `{item['selected']}`  |  Correct Answer: **`{item['correct']}`**")
                st.caption(f"💡 {item['explanation']}")

    # --- SHOW EXAM FORM ---
    else:
        with st.form("random_exam_form"):
            student_answers = {}
            for idx, q in enumerate(questions, start=1):
                st.markdown(f"#### Question {idx} of {len(questions)}")
                st.write(q["question"])
                choice = st.radio(
                    label=f"Select answer for Q{idx}:",
                    options=q["options"],
                    index=None,
                    key=f"q_{idx}_{q['id']}",
                    label_visibility="collapsed"
                )
                student_answers[q["id"]] = choice
                st.markdown("---")

            submit_exam = st.form_submit_button("✅ Submit Exam", type="primary", use_container_width=True)

            if submit_exam:
                unanswered = [idx for idx, q in enumerate(questions, start=1) if not student_answers.get(q["id"])]
                if unanswered:
                    st.error(
                        f"⚠️ Please answer all questions before submitting. "
                        f"Missing: {', '.join(f'Q{n}' for n in unanswered)}"
                    )
                else:
                    score = 0
                    breakdown = []
                    for q in questions:
                        selected = student_answers[q["id"]]
                        is_correct = selected == q["answer"]
                        if is_correct:
                            score += 1
                        breakdown.append({
                            "question": q["question"],
                            "selected": selected,
                            "correct": q["answer"],
                            "is_correct": is_correct,
                            "explanation": q["explanation"]
                        })

                    db.save_exam_submission(
                        student_name=student_name,
                        grade_class=grade_class,
                        score=score,
                        total=len(questions),
                        answers={str(k): v for k, v in student_answers.items()}
                    )

                    st.session_state.exam_submitted = True
                    st.session_state.exam_result = {
                        "score": score,
                        "total": len(questions),
                        "breakdown": breakdown
                    }
                    st.rerun()

# ==========================================
# 3. TEACHER / ADMIN SCORE EXPORT PANEL
# ==========================================
st.markdown("---")
with st.expander("📥 Teacher Score Sheet & CSV Download"):
    TEACHER_PIN = "Ezechinyere001"
    pin = st.text_input("Enter Teacher PIN:", type="password", key="teacher_score_pin")

    if pin == TEACHER_PIN:
        all_submissions = db.get_all_exam_submissions()
        filter_class = st.selectbox(
            "Filter Class to Download:",
            ["All Classes (JS1–SS2)"] + list(EXAM_CLASSES.keys()),
            key="score_filter_class"
        )

        filtered_rows = (
            all_submissions
            if filter_class == "All Classes (JS1–SS2)"
            else [s for s in all_submissions if s.get("grade_class") == filter_class]
        )

        st.markdown(f"### 📊 Recorded Scores ({len(filtered_rows)})")
        if filtered_rows:
            display_rows = [
                {
                    "Student Name": s.get("student_name"),
                    "Class": s.get("grade_class"),
                    "Score": f"{s.get('score')}/{s.get('total_questions', QUESTIONS_PER_EXAM)}",
                    "Percentage": f"{s.get('percentage')}%",
                    "Submitted At": str(s.get("submitted_at", ""))[:19]
                }
                for s in filtered_rows
            ]
            st.dataframe(display_rows, use_container_width=True)

            csv_data = build_scores_csv(filtered_rows)
            safe_filename = filter_class.lower().replace(" ", "_").replace("(", "").replace(")", "").replace("–", "-")
            st.download_button(
                label="⬇️ Download Class Scores (CSV)",
                data=csv_data,
                file_name=f"ai_exam_scores_{safe_filename}.csv",
                mime="text/csv",
                type="primary",
                use_container_width=True
            )
        else:
            st.info("No student scores recorded yet.")

        if st.button("🗑️ Clear All Recorded Scores", use_container_width=True):
            db.clear_exam_submissions()
            st.rerun()
    elif pin:
        st.error("Incorrect Teacher PIN.")