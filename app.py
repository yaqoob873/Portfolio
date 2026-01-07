import streamlit as st

# ------------------ PAGE CONFIG ------------------
st.set_page_config(
    page_title="AI Engineer Portfolio",
    page_icon="🤖",
    layout="wide"
)

# ------------------ CUSTOM CSS WITH COLORS & BACKGROUND ------------------
st.markdown("""
<style>
/* Page background */
[data-testid="stAppViewContainer"] {
    background-color: #f7f8fa;
}

/* Hero title gradient */
.main-title {
    font-size: 48px;
    font-weight: 700;
    background: linear-gradient(90deg, #0a74da, #00bfff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

/* Subtitle */
.subtitle {
    font-size: 22px;
    color: #555;
}

/* Section titles */
.section-title {
    font-size: 32px;
    margin-top: 40px;
    color: #0a74da;
    border-bottom: 2px solid #00bfff;
    padding-bottom: 5px;
}

/* Skill boxes */
.skill-box {
    padding: 10px 15px;
    border-radius: 10px;
    background: linear-gradient(135deg, #0a74da, #00bfff);
    color: #fff;
    font-weight: 600;
    display: inline-block;
    margin: 3px;
    transition: transform 0.2s;
}
.skill-box:hover {
    transform: scale(1.05);
}

/* Project boxes */
.project-box {
    padding: 20px;
    border-radius: 12px;
    background-color: #ffffff;
    margin-bottom: 20px;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.1);
    transition: transform 0.2s, box-shadow 0.2s;
}
.project-box:hover {
    transform: translateY(-5px);
    box-shadow: 0px 8px 20px rgba(0,0,0,0.15);
}

/* Project title */
.project-title {
    font-size: 24px;
    font-weight: 600;
    color: #0a74da;
}

/* Project tech stack */
.project-tech {
    color: #333;
    margin-bottom: 10px;
}

/* Contact section */
.contact-info {
    color: #333;
    font-size: 18px;
}
</style>
""", unsafe_allow_html=True)

# ------------------ HERO SECTION ------------------
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("<div class='main-title'>🤖 Muhammad Yaqoob – AI Engineer</div>", unsafe_allow_html=True)
    st.markdown("<div class='subtitle'>Building Intelligent Systems with ML, DL & AI Agents</div>", unsafe_allow_html=True)
    st.write("""
I am an **AI Engineer** specializing in:
- Machine Learning & Deep Learning
- AI Agents (LangChain & LangGraph)
- LLM-powered applications
- Data-driven systems with Python
- Scalable AI APIs & dashboards
- RAG based applications
""")


# ------------------ SKILLS SECTION ------------------
st.markdown("<div class='section-title'>🛠 Skills & Tools</div>", unsafe_allow_html=True)
st.markdown(
    """
    <div style="display: flex; gap: 10px; flex-wrap: wrap;">
        <span style="background: linear-gradient(135deg, #0a74da, #00bfff);margin: 3px; padding: 8px 16px; border-radius: 10px; font-weight: bold; color: #fff;">Python</span>
        <span style="background: linear-gradient(135deg, #0a74da, #00bfff);margin: 3px; padding: 8px 16px; border-radius: 10px; font-weight: bold; color: #fff;">Pandas</span>
        <span style="background: linear-gradient(135deg, #0a74da, #00bfff);margin: 3px; padding: 8px 16px; border-radius: 10px; font-weight: bold; color: #fff;">NumPy</span>
        <span style="background: linear-gradient(135deg, #0a74da, #00bfff);margin: 3px; padding: 8px 16px; border-radius: 10px; font-weight: bold; color: #fff;">Matplotlib</span>
        <span style="background: linear-gradient(135deg, #0a74da, #00bfff);margin: 3px; padding: 8px 16px; border-radius: 10px; font-weight: bold; color: #fff;">Machine Learning</span>
        <span style="background: linear-gradient(135deg, #0a74da, #00bfff);margin: 3px; padding: 8px 16px; border-radius: 10px; font-weight: bold; color: #fff;">Deep Learning</span>
        <span style="background: linear-gradient(135deg, #0a74da, #00bfff);margin: 3px; padding: 8px 16px; border-radius: 10px; font-weight: bold; color: #fff;">AI Agents</span>
        <span style="background: linear-gradient(135deg, #0a74da, #00bfff);margin: 3px; padding: 8px 16px; border-radius: 10px; font-weight: bold; color: #fff;">LangChain</span>
    </div>
    <div style="display: flex; gap: 10px; flex-wrap: wrap;">
        <span style="background: linear-gradient(135deg, #0a74da, #00bfff);margin: 3px; padding: 8px 16px; border-radius: 10px; font-weight: bold; color: #fff;">LangGraph</span>
        <span style="background: linear-gradient(135deg, #0a74da, #00bfff);margin: 3px; padding: 8px 16px; border-radius: 10px; font-weight: bold; color: #fff;">LLMs</span>
        <span style="background: linear-gradient(135deg, #0a74da, #00bfff);margin: 3px; padding: 8px 16px; border-radius: 10px; font-weight: bold; color: #fff;">RAG</span>
        <span style="background: linear-gradient(135deg, #0a74da, #00bfff);margin: 3px; padding: 8px 16px; border-radius: 10px; font-weight: bold; color: #fff;">FastAPI</span>
        <span style="background: linear-gradient(135deg, #0a74da, #00bfff);margin: 3px; padding: 8px 16px; border-radius: 10px; font-weight: bold; color: #fff;"> Flask</span>
        <span style="background: linear-gradient(135deg, #0a74da, #00bfff);margin: 3px; padding: 8px 16px; border-radius: 10px; font-weight: bold; color: #fff;">Streamlit</span>
    </div>
    """,
    unsafe_allow_html=True
)

# ------------------ EXPERTISE SECTION ------------------
st.markdown("<div class='section-title'>🧠 Core Expertise</div>", unsafe_allow_html=True)
st.write("""
✅ **Machine Learning & Deep Learning** – Model training, evaluation, CNN, LSTM, Hybrid models, Feature engineering & EDA  
✅ **AI Agents & LLM Systems** – Multi-agent architectures, LangChain & LangGraph workflows, RAG systems  
✅ **Backend & Deployment** – REST APIs with FastAPI & Flask, Interactive dashboards with Streamlit, Production-ready AI applications
""")

# ------------------ PROJECTS SECTION ------------------
st.markdown("<div class='section-title'>📂 Projects</div>", unsafe_allow_html=True)

# -------- PROJECT 1: AquaAi --------
with st.container():
    # Add project image
    st.markdown("<div class='project-box'>", unsafe_allow_html=True)
    st.markdown("<div class='project-title'>💧 AquaAi – Water Problem Solution</div>", unsafe_allow_html=True)
    st.image("assets/aquaai.jpg", caption="AquaAi Project Screenshot", use_container_width=True)
    st.markdown("<div class='project-tech'>Tech Stack: Python, ML, LLMs, Streamlit</div>", unsafe_allow_html=True)
    st.write("""
- **Problem:** Access to clean water and efficient water management is a global issue.  
- **Solution:** AquaAi predicts water scarcity zones and suggests efficient usage patterns using AI-driven insights.  
- **Impact:** Helps authorities and communities plan water distribution and conservation.  
- **GitHub:** [AquaAi Repository](https://github.com/yaqoob873/rag-chatbot)
""")
    st.markdown("</div>", unsafe_allow_html=True)

# -------- PROJECT 2: ICMPv6 Detection --------
with st.container():
    st.markdown("<div class='project-box'>", unsafe_allow_html=True)
    st.markdown("<div class='project-title'>🛡 ICMPv6 & Network Attack Detection</div>", unsafe_allow_html=True)
    st.image("assets/icmp.png", use_container_width=True)
    st.markdown("<div class='project-tech'>Tech Stack: Python, Pandas, Scikit-learn,Machine learning</div>", unsafe_allow_html=True)
    st.write("""
- **Problem:** Network vulnerabilities and attacks like ICMPv6 can compromise security.  
- **Solution:** ML model detects ICMPv6 and other network attacks in real-time.  
- **Impact:** Improves network security and proactive threat detection.  
- **GitHub:** [ICMPv6 Detection Repository](https://github.com/yaqoob873/ICMP-)
""")
    st.markdown("</div>", unsafe_allow_html=True)

# -------- PROJECT 3: Brain Tumor Detection --------
with st.container():
    st.markdown("<div class='project-box'>", unsafe_allow_html=True)
    st.markdown("<div class='project-title'>🧠 Brain Tumor Detection</div>", unsafe_allow_html=True)
    st.markdown("<div class='project-tech'>Tech Stack: Python, CNN, Deep Learning</div>", unsafe_allow_html=True)
    st.write("""
- **Problem:** Early detection of brain tumors is critical for treatment.  
- **Solution:** Deep Learning model identifies tumor regions in MRI scans with high accuracy.  
- **Impact:** Supports doctors in diagnosis and treatment planning.  
- **Kaggle:** [Brain Tumor Detection Dataset & Notebook](https://www.kaggle.com/code/kamran56/3d-u-net-brats2020-brain-tumor-segmentation-model)
""")
    st.markdown("</div>", unsafe_allow_html=True)

# -------- PROJECT 4: IoT-Based Attack Detection --------
with st.container():
    st.markdown("<div class='project-box'>", unsafe_allow_html=True)
    st.markdown("<div class='project-title'>📡 IoT-Based Attack Detection</div>", unsafe_allow_html=True)
    st.markdown("<div class='project-tech'>Tech Stack: Python, ML, IoT Security</div>", unsafe_allow_html=True)
    st.write("""
- **Problem:** IoT devices are vulnerable to attacks.  
- **Solution:** ML models detect anomalous behavior and intrusions in IoT networks.  
- **Impact:** Enhances IoT security for smart homes and industrial systems.  
- **Kaggle:** [IoT Attack Detection Dataset & Notebook](https://www.kaggle.com/code/kamran56/notebook10ebe74793)
""")
    st.markdown("</div>", unsafe_allow_html=True)

# ------------------ CONTACT SECTION ------------------
st.markdown("<div class='section-title'>📬 Contact</div>", unsafe_allow_html=True)
st.write("""
📧 **Email:** yaqoobupwork@gmail.com  
💼 **Kaggle:** https://www.kaggle.com/kamran56  
🐙 **GitHub:** https://github.com/yaqoob873  
🌍 **Available for Freelance & Full-Time AI Roles**
""")
