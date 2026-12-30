import os
import streamlit as st
st.set_page_config(page_title="My Talking Portfolio", layout="wide")
profile = open("profile_data.txt", encoding="utf-8").read()
def section(name):
    lines = profile.splitlines(); out = []; take = False
    for l in lines:
        if l.strip() == name + ":": take = True; continue
        if take and l.strip().endswith(":") and l.strip().isupper(): break
        if take: out.append(l)
    return "\n".join(out).strip()
st.sidebar.title("KL University")
if os.path.exists("kl_logo.png"): st.sidebar.image("kl_logo.png", width=140)
page = st.sidebar.selectbox("Select Page", ["Home", "About", "Education", "Experience", "Research", "Publications", "Projects", "Ask Recruiter Assistant", "Contact"])
if page == "Home":
    if os.path.exists("profile.png"): st.image("profile.png", width=220)
    st.markdown("# **My Talking Portfolio**")
    st.caption("Faculty Portfolio with AI Recruiter Assistant")
    st.subheader("Associate Professor")
    st.write("Department of Computer Science and Engineering, KL University, Andhra Pradesh, India")
    c1, c2, c3 = st.columns(3)
    c1.metric("Teaching Experience", "17 Years"); c2.metric("Designation", "Associate Professor"); c3.metric("Research Focus", "Agentic AI")
    st.divider(); st.subheader("Ask Recruiter Assistant")
    hq = st.text_input("Ask about education, experience, subjects, research, publications, projects, skills", key="home_q")
    if st.button("Ask", key="home_ask"):
        ans = ""
        if "education" in hq.lower() or "qualification" in hq.lower() or "phd" in hq.lower(): ans = section("EDUCATION")
        elif "experience" in hq.lower() or "teach" in hq.lower() or "subject" in hq.lower(): ans = section("TEACHING EXPERIENCE")
        elif "research" in hq.lower(): ans = section("RESEARCH AREAS")
        elif "publication" in hq.lower() or "citation" in hq.lower() or "h-index" in hq.lower(): ans = section("PUBLICATIONS")
        elif "project" in hq.lower(): ans = section("PROJECTS")
        elif "skill" in hq.lower(): ans = section("SKILLS")
        elif "contact" in hq.lower(): ans = section("CONTACT")
        words = [w for w in hq.lower().split() if len(w) > 3]
        lines = [l for l in profile.splitlines() if any(w in l.lower() for w in words)]
        if ans: st.success(ans)
        elif "hire" in hq.lower() or "why" in hq.lower(): st.success("Dr. S. S. Aravinth brings 17 years of teaching experience, PhD qualification, and expertise in AI, ML, Deep Learning and Conversational AI.")
        elif lines:
            for l in lines[:8]: st.write(l)
        else: st.warning("I do not have confirmed information in profile data. Please contact directly.")
elif page == "About":
    st.header("About"); st.write("Dr. S. S. Aravinth is Associate Professor in CSE at KL University with 17 years of teaching experience in AI, ML, Deep Learning and Conversational AI.")
elif page == "Education":
    st.header("Education"); st.text(section("EDUCATION"))
elif page == "Experience":
    st.header("Experience"); st.text(section("TEACHING EXPERIENCE"))
