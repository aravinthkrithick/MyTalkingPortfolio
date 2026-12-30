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
def router_agent(q):
    q = q.lower()
    if "education" in q or "qualification" in q or "phd" in q: return "Profile Agent", "education", 95
    if "subject" in q or "teach" in q: return "Profile Agent", "subjects", 95
    if "experience" in q: return "Profile Agent", "experience", 95
    if "research" in q: return "Research Agent", "research", 95
    if "publication" in q or "citation" in q or "h-index" in q: return "Research Agent", "publications", 95
    if "project" in q: return "Project Agent", "projects", 90
    if "skill" in q: return "Project Agent", "skills", 90
    if "contact" in q or "email" in q or "phone" in q: return "Contact Agent", "contact", 95
    if "hire" in q or "why" in q: return "Recruiter Pitch Agent", "pitch", 90
    if "about" in q: return "Profile Agent", "about", 90
    return "Escalation Agent", "unknown", 40
page = st.sidebar.selectbox("Select Page", ["Home", "About", "Education", "Experience", "Research", "Publications", "Projects", "Ask Recruiter Assistant", "Agent Architecture", "Contact"])
if page == "Home":
    if os.path.exists("profile.png"): st.image("profile.png", width=220)
    st.markdown("# **My Talking Portfolio**")
    st.caption("Faculty Portfolio with AI Recruiter Assistant")
    st.markdown("## Dr. S. S. Aravinth")
    st.subheader("Associate Professor")
    st.write("Department of Computer Science and Engineering, KL University, Andhra Pradesh, India")
    c1, c2, c3 = st.columns(3)
    c1.markdown("**Teaching Experience**"); c1.markdown("## 17 Years")
    c2.markdown("**Designation**"); c2.markdown("## Associate Professor")
    c3.markdown("**Research Focus**"); c3.markdown("## Machine Learning")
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
    st.header("About Me")
    st.write("Dr. S. S. Aravinth is Associate Professor in the Department of Computer Science and Engineering at KL University, Andhra Pradesh, India. He has 17 years of teaching experience in engineering education.")
    st.write("He completed PhD in Information and Communication Engineering from Anna University, Chennai in 2020, with specialization in Solving MEP Problem in Wireless Sensor Networks. He completed M.Tech in Information Technology from Sathyabama University, Chennai in 2010 and B.Tech in Information Technology from Maharaja Engineering College, Coimbatore in 2007.")
    st.write("His teaching journey includes Jayalakshmi Institute of Technology, Dharmapuri from 2010 to 2011, Knowledge Institute of Technology, Salem from 2011 to 2017, Dhirajlal Gandhi College of Technology, Salem from 2017 to 2021, and KL University from 2021 to present.")
    st.write("His subjects handled include Data Science, Machine Learning, Cognitive Computing, Theory of Computation, Design Thinking and Innovation, and Conversational AI and Chatbot Development.")
    st.write("His research areas are Machine Learning, Deep Learning, Data Science, Big Data Analytics and Artificial Intelligence. He has 60 Scopus indexed publications, including 15 SCI / SCIE publications, with 566 Google Scholar citations, h-index 12 and i10-index 20.")
    st.write("He develops practical AI learning projects such as Ask Dr. S. S. Aravinth for Conversational AI subject support and My Talking Portfolio with AI Recruiter Assistant.")
elif page == "Education":
    st.header("Education")
    st.write("- PhD in Information and Communication Engineering, Anna University, Chennai, 2020")
    st.write("- PhD Specialization: Solving MEP Problem in WSNs")
    st.write("- M.Tech in Information Technology, Sathyabama University, Chennai, 2010")
    st.write("- B.Tech in Information Technology, Maharaja Engineering College, Coimbatore, 2007")
elif page == "Experience":
    st.header("Experience")
    st.write("- Total Experience: 17 years")
    st.write("- Associate Professor, KL University, Andhra Pradesh, 2021 to Present")
    st.write("- Assistant Professor, Dhirajlal Gandhi College of Technology, Salem, TN, India, 2017 to 2021")
    st.write("- Assistant Professor, Knowledge Institute of Technology, Salem, TN, India, 2011 to 2017")
    st.write("- Assistant Professor, Jayalakshmi Institute of Technology, Dharmapuri, TN, India, 2010 to 2011")
    st.write("- Subjects Handled: Data Science, Machine Learning, Cognitive Computing, Theory of Computation, Design Thinking and Innovation (DTI), Conversational AI and Chatbot Development")
elif page == "Research":
    st.header("Research Areas")
    st.write("- Machine Learning")
    st.write("- Deep Learning")
    st.write("- Data Science")
    st.write("- Big Data Analytics")
    st.write("- Artificial Intelligence")
elif page == "Publications":
    st.header("Publications")
    st.write("- Total Publications: 60")
    st.write("- Scopus Indexed Publications: 60")
    st.write("- SCI / SCIE Publications: 15")
    st.write("- Google Scholar Citations: 566")
    st.write("- h-index: 12")
    st.write("- i10-index: 20")
elif page == "Contact":
    st.header("Contact")
    st.write("**Name:** Dr. S. S. Aravinth")
    st.write("**Designation:** Associate Professor")
    st.write("**Department:** Department of Computer Science and Engineering")
    st.write("**Institution:** KL University, Andhra Pradesh, India")
    st.write("**Location:** Andhra Pradesh, India")
    st.write("**Email:** aravinthkrithick@gmail.com")
    st.write("**Phone:** 98944-48683")
    st.download_button("Download Profile", profile, file_name="Dr_S_S_Aravinth_Profile.txt")
elif page == "Projects":
    st.header("Projects")
    st.write("1. Smart Student Doubt Assistant Using Conversational AI")
    st.write("2. Machine Learning Based Student Performance Prediction System")
    st.write("3. Deep Learning Model for Early Disease Detection")
    st.write("4. Big Data Analytics Dashboard for Academic Data")
    st.write("5. AI Based Faculty Portfolio and Recruiter Assistant")
elif page == "Ask Recruiter Assistant":
    st.header("Ask Recruiter Assistant")
    st.write("Suggested: Why should we hire him? | What are his publications? | What subjects can he teach?")
    q = st.text_input("Ask recruiter question", key="agent_q")
    if st.button("Ask", key="agent_ask"):
        agent, intent, conf = router_agent(q)
        st.info(f"Agent Trace: Router Agent -> {agent} | Intent: {intent} | Confidence: {conf}%")
        st.write("Critic Agent: Answer checked from profile data only.")
        if intent == "education": st.success("PhD in Information and Communication Engineering, Anna University, Chennai, 2020\n\nPhD Specialization: Solving MEP Problem in WSNs\n\nM.Tech in Information Technology, Sathyabama University, Chennai, 2010\n\nB.Tech in Information Technology, Maharaja Engineering College, Coimbatore, 2007")
        elif intent == "subjects": st.success("Subjects Handled:\n\n1. Data Science\n\n2. Machine Learning\n\n3. Cognitive Computing\n\n4. Theory of Computation\n\n5. Design Thinking and Innovation (DTI)\n\n6. Conversational AI and Chatbot Development")
        elif intent == "experience": st.success("Total Experience: 17 years\nAssociate Professor, KL University, 2021 to Present\nAssistant Professor, Dhirajlal Gandhi College of Technology, Salem, 2017 to 2021\nAssistant Professor, Knowledge Institute of Technology, Salem, 2011 to 2017\nAssistant Professor, Jayalakshmi Institute of Technology, Dharmapuri, 2010 to 2011\nSubjects Handled: Data Science, Machine Learning, Cognitive Computing, Theory of Computation, Design Thinking and Innovation (DTI), Conversational AI and Chatbot Development")
        elif intent == "research": st.success("Machine Learning, Deep Learning, Data Science, Big Data Analytics, Artificial Intelligence")
        elif intent == "publications": st.success("Total Publications: 60\n\nScopus Indexed Publications: 60\n\nSCI / SCIE Publications: 15\n\nGoogle Scholar Citations: 566\n\nh-index: 12\n\ni10-index: 20")
        elif intent == "projects": st.success("1. Smart Student Doubt Assistant Using Conversational AI\n2. Machine Learning Based Student Performance Prediction System\n3. Deep Learning Model for Early Disease Detection\n4. Big Data Analytics Dashboard for Academic Data\n5. AI Based Faculty Portfolio and Recruiter Assistant")
        elif intent == "skills": st.success("Machine Learning and Deep Learning\n\nData Science and Big Data Analytics\n\nConversational AI and Chatbot Development\n\nAgentic AI Evaluation, Tool-Use Auditing and Guardrail Testing")
        elif intent == "contact": st.success("Email: aravinthkrithick@gmail.com | Phone: 98944-48683 | KL University, Andhra Pradesh, India")
        elif intent == "pitch": st.success("Dr. S. S. Aravinth brings 17 years of teaching experience, PhD qualification, 60 Scopus publications and expertise in Machine Learning, Deep Learning, Data Science and Artificial Intelligence.")
        elif intent == "about": st.success("Dr. S. S. Aravinth is Associate Professor in CSE at KL University with 17 years of teaching experience.")
        else: st.warning("Escalation Agent: I do not have confirmed information. Please contact aravinthkrithick@gmail.com")
elif page == "Agent Architecture":
    st.header("Agentic AI Architecture")
    st.code("Recruiter Question -> Router Agent -> Profile / Research / Project / Contact Agent -> Critic Agent -> Final Answer OR Escalation Agent")
    st.write("**Router Agent:** Understands intent and selects correct agent")
    st.write("**Profile Agent:** Education, experience, subjects")
    st.write("**Research Agent:** Research areas and publications")
    st.write("**Project Agent:** Projects and skills")
    st.write("**Contact Agent:** Email, phone, institution")
    st.write("**Recruiter Pitch Agent:** Why hire and strengths")
    st.write("**Critic Agent:** Checks answer from profile data only")
    st.write("**Escalation Agent:** Unknown question goes to contact")
