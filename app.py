import streamlit as st

st.set_page_config(page_title="My Resume", page_icon="📄")

st.title("Your Name")
st.subheader("Aspiring Software Developer")

st.write("📍 Kansas City, MO")
st.write("📧 your.email@example.com")
st.write("🔗 GitHub: https://github.com/yourusername")

st.divider()

st.header("About Me")
st.write("""
I am a motivated beginner Python developer interested in
software development, problem-solving, and technology.
I enjoy learning new skills and building projects.
""")

st.header("Technical Skills")
st.write("- Python")
st.write("- HTML and CSS")
st.write("- Git and GitHub")
st.write("- Problem Solving")

st.header("Education")
st.write("School or College Name")
st.write("Degree or Certification | Graduation Year")

st.header("Projects")
st.subheader("Python Calculator")
st.write("Built a basic calculator using Python.")

st.subheader("To-Do List")
st.write("Created a Python application to manage daily tasks.")

st.header("Work Experience")
st.write("Job Title | Company | Dates")
st.write("- Describe your responsibilities and achievements.")

st.header("Contact")
st.write("Email: your.email@example.com")

st.success("Thank you for viewing my resume!")