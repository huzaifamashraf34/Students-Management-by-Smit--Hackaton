import streamlit as st
import pandas as pd

from services.storage import JSONStorage
from services.manager import StudentManager, NotFoundError


def student_to_row(s):
    return {
        "ID": s.id,
        "Name": s.name,
        "Age": s.age,
        "Grade": s.grade,
        "GPA": s.gpa,
        "Performance": s.performance,
    }


def run_app():
    st.set_page_config(page_title="Student Management", layout="wide")
    st.title("Student Management System")

    storage = JSONStorage("data/students.json")
    manager = StudentManager(storage)

    # Sidebar: Add student
    st.sidebar.header("Add / Update Student")
    form = st.sidebar.form(key="add_form")
    name = form.text_input("Name")
    age = form.number_input("Age", min_value=3, max_value=120, value=15)
    grade = form.text_input("Grade / Class", value="10")
    gpa = form.number_input("GPA", min_value=0.0, max_value=4.0, value=3.0, step=0.1, format="%.2f")
    add_btn = form.form_submit_button("Add Student")

    if add_btn:
        try:
            s = manager.add_student(name=name, age=int(age), grade=grade, gpa=float(gpa))
            st.sidebar.success(f"Added: {s.name} (ID: {s.id})")
        except Exception as e:
            st.sidebar.error(f"Error adding student: {e}")

    # Filters
    st.subheader("Filter & Search")
    cols = st.columns([1, 1, 1, 1])
    qname = cols[0].text_input("Name contains")
    qgrade = cols[1].text_input("Grade (exact)")
    min_age = cols[2].number_input("Min age", min_value=0, value=0)
    max_age = cols[3].number_input("Max age", min_value=0, value=120)
    perf = st.selectbox("Performance", options=["", "Excellent", "Good", "Needs Improvement"])
    if st.button("Apply Filters"):
        results = manager.search(name=qname or None, grade=qgrade or None,
                                 min_age=(min_age or None), max_age=(max_age or None),
                                 performance=(perf or None))
    else:
        results = manager.list_students()

    # Display table
    st.subheader("Students")
    df = pd.DataFrame([student_to_row(s) for s in results])
    if df.empty:
        st.info("No students found.")
    else:
        st.dataframe(df)

    # Select student to update/delete
    st.subheader("Update or Delete Student")
    ids = [s.id for s in manager.list_students()]
    if ids:
        sel = st.selectbox("Select student ID", options=[""] + ids)
        if sel:
            try:
                s = manager.find(sel)
                with st.form(key="update_form"):
                    new_name = st.text_input("Name", value=s.name)
                    new_age = st.number_input("Age", min_value=3, max_value=120, value=s.age)
                    new_grade = st.text_input("Grade", value=s.grade)
                    new_gpa = st.number_input("GPA", min_value=0.0, max_value=4.0, value=s.gpa, step=0.1, format="%.2f")
                    upd, dele = st.form_submit_button("Update Student"), st.form_submit_button("Delete Student")
                    if upd:
                        try:
                            manager.update_student(sel, name=new_name, age=int(new_age), grade=new_grade, gpa=float(new_gpa))
                            st.success("Student updated")
                        except Exception as e:
                            st.error(f"Update failed: {e}")
                    if dele:
                        try:
                            manager.delete_student(sel)
                            st.success("Student deleted")
                        except NotFoundError:
                            st.error("Student not found")
            except Exception as e:
                st.error(f"Error: {e}")
    else:
        st.info("No students available to update or delete.")
