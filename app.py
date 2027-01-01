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
st.write("- Project Technical Lead. Attends client meetings independently. Ensures client timing is met. Delineates work to others within the project. ")
st.write("- Utilizes techniques and skills using labortory instruments (e.g. Gas Chromatography, High-Performance Liquid Chromatography, UV-Vis spectrometer, and Karl Fisher). ")
st.write("Associate Scientist (Incoming QC-Raw Materials) | Catalent Pharma Solutions | September 2016 – September 2020")
st.write("- Utilized pharmacopeia on a daily basis, including USP, EP, JP, JPE.")
st.write("- Drafted and reviewed certificate of analyses and analytical results forms (ARFs). Drafted and reviewed specifications and SOPs. .")
st.write("Undergraduate Researcher | University of Nebraska-Lincoln | June 2015- August 2015")
st.write("- Utilize techniques and skills in using laboratory instruments (e.g. Thermal Cycler (qPCR), Electrophoresis, Western Blot, and SDS-PAGE).")
st.write("Undergraduate Researcher | University of Missouri – Kansas City | September 2015- May 2015")
st.write("- Assisted in glassware cleaning for graduate student researcher. Other miscellaneous duties assigned.")
st.write("Cashier, Produce Associate, Floor Associate | Cosentino’s Apple Market | March 2009 – June 2016")
st.write("- As a senior cashier, helped supervise the front floor. Directed inexperienced cashiers when to face the store and when to be present in front. Assisted in conflict resolution for inexperienced cashiers. Assisted in hands on experience with inexperienced cashiers..")

st.header("Technical Skills")
st.write("- Python")
st.write("- HTML and CSS")
st.write("- Git and GitHub")
st.write("- Problem Solving")

st.header("Education")
st.write("University of Missouri – Kansas City")
st.write("Bachelor of Science in Chemistry | June 2016")
st.write("Northwest Missouri State University - Maryville MO")
st.write("Master of Science in Data Analytics | December 2024")

st.header("Projects")
st.subheader("Python Calculator")
st.write("Built a basic calculator using Python.")

st.subheader("To-Do List")
st.write("Created a Python application to manage daily tasks.")

st.header("Contact")
st.write("Email: hmassey12@outlook.com")

st.success("Thank you for viewing my resume!")