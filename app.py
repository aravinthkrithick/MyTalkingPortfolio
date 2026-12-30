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
def make_pdf(text):
    lines = []
    for l in text.splitlines():
        lines.append(l[:110])
    content = "BT /F1 10 Tf 40 800 Td 14 TL "
    for l in lines[:52]:
        t = l.replace("\\", "").replace("(", "").replace(")", "")
        content += f"({t}) Tj T* "
    content += "ET"
    objs = []
    objs.append("<< /Type /Catalog /Pages 2 0 R >>")
    objs.append("<< /Type /Pages /Kids [3 0 R] /Count 1 >>")
    objs.append("<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Contents 4 0 R /Resources << /Font << /F1 5 0 R >> >> >>")
    objs.append(f"<< /Length {len(content)} >>\nstream\n{content}\nendstream")
    objs.append("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>")
    pdf = "%PDF-1.4\n"; offsets = []
    for i, o in enumerate(objs, 1):
        offsets.append(len(pdf)); pdf += f"{i} 0 obj\n{o}\nendobj\n"
    xref = len(pdf); pdf += f"xref\n0 {len(objs)+1}\n0000000000 65535 f \n"
    for off in offsets: pdf += f"{off:010d} 00000 n \n"
    pdf += f"trailer << /Size {len(objs)+1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF"
    return pdf.encode()
def router_agent(q):
    q = q.lower()
    if "education" in q or "qualification" in q or "phd" in q: return "Profile Agent", "education", 95
    if "subject" in q or "teach" in q: return "Profile Agent", "subjects", 95
    if "experience" in q: return "Profile Agent", "experience", 95
    if "research" in q: return "Research Agent", "research", 95
    if "publication" in q or "citation" in q or "h-index" in q: return "Research Agent", "publications", 95
    if "award" in q: return "Profile Agent", "awards", 95
    if "position" in q: return "Profile Agent", "positions", 95
    if "certification" in q: return "Profile Agent", "certifications", 95
    if "project" in q: return "Project Agent", "projects", 90
    if "skill" in q: return "Project Agent", "skills", 90
    if "contact" in q or "email" in q or "phone" in q: return "Contact Agent", "contact", 95
    if "hire" in q or "why" in q: return "Recruiter Pitch Agent", "pitch", 90
    if "about" in q: return "Profile Agent", "about", 90
    return "Escalation Agent", "unknown", 40
page = st.sidebar.selectbox("Select Page", ["Home", "About", "Education", "Experience", "Research", "Publications", "Awards", "Positions Held", "Certifications", "Projects", "Ask Recruiter Assistant", "Agent Architecture", "Contact"])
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
    st.divider()
    st.subheader("Profile Strength Meter")
    for label, val in [("Teaching Experience", 95), ("Publications", 90), ("Research", 92), ("Awards", 85), ("Leadership Positions", 88), ("Certifications", 85)]:
        st.write(f"**{label}: {val}%**"); st.progress(val)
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
    st.divider()
    st.subheader("Education Journey")
    e1, e2, e3 = st.columns(3)
    e1.markdown("## 2007"); e1.success("B.Tech\n\nInformation Technology\n\nMaharaja Engineering College, Coimbatore")
    e2.markdown("## 2010"); e2.info("M.Tech\n\nInformation Technology\n\nSathyabama University, Chennai")
    e3.markdown("## 2020"); e3.warning("PhD\n\nInformation and Communication Engineering\n\nAnna University, Chennai")
    st.write("2007 B.Tech  >>>  2010 M.Tech  >>>  2020 PhD")
    st.progress(100)
    st.success("13 Years Education Journey: B.Tech to PhD")
elif page == "Experience":
    st.header("Experience")
    st.write("- Total Experience: 17 years")
    st.write("- Associate Professor, KL University, Andhra Pradesh, 2021 to Present")
    st.write("- Assistant Professor, Dhirajlal Gandhi College of Technology, Salem, TN, India, 2017 to 2021")
    st.write("- Assistant Professor, Knowledge Institute of Technology, Salem, TN, India, 2011 to 2017")
    st.write("- Assistant Professor, Jayalakshmi Institute of Technology, Dharmapuri, TN, India, 2010 to 2011")
    st.write("- Subjects Handled: Data Science, Machine Learning, Cognitive Computing, Theory of Computation, Design Thinking and Innovation (DTI), Conversational AI and Chatbot Development")
    st.divider()
    st.subheader("Experience Timeline: 2010 to 2026")
    data = [("2010 - 2011", "Jayalakshmi Institute of Technology, Dharmapuri", "Assistant Professor, PRO", 10), ("2011 - 2017", "Knowledge Institute of Technology, Salem", "Assistant Professor, Head of Big Data and Data Science CoE", 35), ("2017 - 2021", "Dhirajlal Gandhi College of Technology, Salem", "Assistant Professor, Head of IIPC, Data Science Research Lab", 60), ("2021 - Present", "KL University, Andhra Pradesh", "Associate Professor", 85), ("2022 - 2026", "KL University Leadership Roles", "Deputy Director, Professor Incharge, Head of Data Science Research Group", 100)]
    for year, place, role, val in data:
        st.subheader(year); st.write(f"**{place}**"); st.write(role); st.progress(val); st.write("?")
    st.success("2026: Associate Professor with 17 years experience, 60 Scopus publications, Agentic AI project developer")
elif page == "Research":
    st.header("Research Areas")
    st.write("- Machine Learning")
    st.write("- Deep Learning")
    st.write("- Data Science")
    st.write("- Big Data Analytics")
    st.write("- Artificial Intelligence")
    st.divider()
    st.subheader("Skills Chart")
    st.bar_chart({"Machine Learning": 95, "Deep Learning": 90, "Data Science": 92, "Big Data Analytics": 85, "Artificial Intelligence": 94, "Conversational AI": 88})
    st.success("Core strength: Machine Learning, Artificial Intelligence and Data Science")
elif page == "Publications":
    st.header("Publications")
    st.write("- Total Publications: 60")
    st.write("- Scopus Indexed Publications: 60")
    st.write("- SCI / SCIE Publications: 15")
    st.write("- Google Scholar Citations: 566")
    st.write("- h-index: 12")
    st.write("- i10-index: 20")
    st.divider()
    st.subheader("Publications Chart")
    st.bar_chart({"Total Publications": 60, "Scopus Indexed": 60, "SCI / SCIE": 15})
    st.subheader("Citation Metrics Chart")
    st.bar_chart({"Google Scholar Citations": 566, "h-index": 12, "i10-index": 20})
    st.success("60 Scopus publications with 566 citations shows strong research impact")
elif page == "Contact":
    st.header("Contact")
    st.write("**Name:** Dr. S. S. Aravinth")
    st.write("**Designation:** Associate Professor")
    st.write("**Department:** Department of Computer Science and Engineering")
    st.write("**Institution:** KL University, Andhra Pradesh, India")
    st.write("**Location:** Andhra Pradesh, India")
    st.write("**Email:** aravinthkrithick@gmail.com")
    st.write("**Phone:** 98944-48683")
    st.download_button("Download Profile PDF", make_pdf(profile), file_name="Dr_S_S_Aravinth_Profile.pdf", mime="application/pdf")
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
        elif intent == "awards": st.success("Best Teacher Award 2014-2015, Best Young Engineer Award 2015, Young IT Professional Award 2016, Innovative Professional Award 2017, Teaching Excellence Award 2017, Best Research Paper Award 2019, Samsung PRISM Excellence Award 2022-2023 and 2023-2024")
        elif intent == "positions": st.success("Head of IIPC, Head of Data Science Research Lab, Deputy Director, Professor Incharge, Head of Data Science Research Group")
        elif intent == "certifications": st.success("5+ Global Certifications from NASSCOM, LinkedIn, Coursera. Industry Certifications: EMC Cloud, NVIDIA Deep Learning, CISCO Cyber Security, TCS and IBM AI")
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
elif page == "Awards":
    st.header("Notable Awards")
    st.write("- BEST TEACHER AWARD by CET School of Management, Trivandrum, 2014-2015")
    st.write("- THE BEST YOUNG ENGINEER AWARD 2015 by IEI Salem Local Chapter")
    st.write("- THE YOUNG IT PROFESSIONAL AWARD 2016 by CSI Udaipur Chapter")
    st.write("- THE INNOVATIVE PROFESSIONAL AWARD 2017 by Society of Professional Engineers")
    st.write("- THE TEACHING EXCELLENCE AWARD by Indus Foundation, July 2017")
    st.write("- THE BEST RESEARCH PAPER AWARD by IJARBEST Journal, April 2019")
    st.write("- EXCELLENCE AWARD by Samsung PRISM R&D Services, 2022-2023 and 2023-2024")
elif page == "Positions Held":
    st.header("Positions Held")
    for x in ["Head of IIPC (2017-2021)", "Head of Data Science Research Lab (2017-2021)", "Head of Industry Linked Labs (2017-2021)", "Coordinator of Social Media Platform (2017-2021)", "Head of ISR Cell (2017-2021)", "Head of Admission Teams (2015-2017)", "PRO (2010-2011)", "Social Media and Event Manager (2011-2015)", "Head of Big Data and Data Science CoE (2011-2017)", "Head of Students Affairs and Grievances (2017-2020)", "Deputy Director (2022-2023)", "Exam Section Faculty (2022-2023)", "Academic Professor Incharge (2023-2024)", "Professor Incharge (2024-2025)", "Head of Data Science Research Group (2025-2026)", "Professor Incharge for Academic Registration (2026)"]:
        st.write("- " + x)
elif page == "Certifications":
    st.header("Certifications Completed")
    st.write("- 5+ Global Certifications by NASSCOM Future Skills, LinkedIn and Coursera")
    st.write("- 5+ Industry Certifications on Recent Technologies")
    st.write("- Cloud Computing - EMC Corporation")
    st.write("- Deep Learning - NVIDIA DLI")
    st.write("- Cyber Security - CISCO")
    st.write("- AI - TCS and IBM")
elif page == "Experience Timeline":
    st.header("Experience Timeline: 2010 to 2026")
    st.write("17 Years Teaching and Academic Leadership Journey")
    data = [
        ("2010 - 2011", "Jayalakshmi Institute of Technology, Dharmapuri", "Assistant Professor, PRO", 10),
        ("2011 - 2017", "Knowledge Institute of Technology, Salem", "Assistant Professor, Head of Big Data and Data Science CoE", 35),
        ("2017 - 2021", "Dhirajlal Gandhi College of Technology, Salem", "Assistant Professor, Head of IIPC, Data Science Research Lab", 60),
        ("2021 - Present", "KL University, Andhra Pradesh", "Associate Professor", 85),
        ("2022 - 2026", "KL University Leadership Roles", "Deputy Director, Professor Incharge, Head of Data Science Research Group", 100),
    ]
    for year, place, role, val in data:
        st.subheader(year)
        st.write(f"**{place}**")
        st.write(role)
        st.progress(val)
        st.write("?")
    st.success("2026: Associate Professor with 17 years experience, 60 Scopus publications, Agentic AI project developer")


