
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Student Grade Manager",
    page_icon="🎓",
    layout="wide"
)

# Initialize session state
if "students" not in st.session_state:
    st.session_state.students = []


# Grade calculation
def get_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


# Application title
st.title("🎓 Student Grade Manager")
st.write("Manage student records and academic performance.")

st.divider()

# Add student form
st.subheader("Add New Student")

with st.form("student_form"):

    name = st.text_input("Student Name")

    mark = st.number_input(
        "Student Mark",
        min_value=0,
        max_value=100,
        value=0,
        step=1
    )

    submit = st.form_submit_button("Add Student")

    if submit:
        if not name.strip():
            st.error("Please enter a student name.")
        else:
            st.session_state.students.append({
                "Name": name.strip(),
                "Mark": mark,
                "Grade": get_grade(mark)
            })

            st.success(f"{name} added successfully!")

# Display records
st.divider()
st.subheader("Student Records")

students = st.session_state.students

if students:

    st.table(students)

    marks = [student["Mark"] for student in students]

    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    st.subheader("Class Performance")

    col1, col2, col3 = st.columns(3)

    col1.metric("Average", f"{average:.2f}")
    col2.metric("Highest", highest)
    col3.metric("Lowest", lowest)

    st.caption(f"Total Students: {len(students)}")

else:
    st.info("No students added yet. Start by adding your first student!")
