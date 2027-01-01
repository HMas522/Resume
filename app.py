import streamlit as st

st.set_page_config(page_title="My Resume", page_icon="📄")

st.title("Hayley Massey")
st.subheader("Analytic Chemist / Data Analyst / Business Professional")

st.write("📍 Kansas City, MO")
st.write("📧 Hmassey12@outlook.com")
st.write("🔗 GitHub: https://github.com/HMas522")

st.divider()

st.header("About Me")
st.write("""
I am a motivated beginner Python developer interested in
software development, problem-solving, and technology.
I enjoy learning new skills and building projects.
""")

st.header("Professional Experience")
st.write("Scientist II (Analytics) | Catalent Pharma Solutions | September 2020 – Present")
st.write("- Utilize techniques and skills in using laboratory instruments (e.g. Gas Chromatography, 
         High-Performance Liquid Chromatography, UV-Vis spectrometer, and Karl Fisher) and other scientific equipment.")
st.write("- Project Technical Lead. Attends client meetings independently. Ensures client timing is met. Delineates work to others within the project. ")
st.write("Associate Scientist (Incoming QC-Raw Materials) | Catalent Pharma Solutions | September 2016 – September 2020")
st.write("- Describe your responsibilities and achievements.")
st.write("Job Title | Company | Dates")
st.write("- Describe your responsibilities and achievements.")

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

st.header("Contact")
st.write("Email: your.email@example.com")

st.success("Thank you for viewing my resume!")