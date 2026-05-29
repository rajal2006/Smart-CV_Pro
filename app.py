# app.py
# The main Streamlit web application for Smart CV Pro.
# Features a modern dark SaaS theme, circular Matplotlib donut chart gauges,
# skills category pie charts, metric grids, custom CSS animations, and modular sidebar routing.

import os
import streamlit as st
import pandas as pd
import matplotlib
# Prevent headless server display crashes
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import helper
import skill_data

# Page Setup
st.set_page_config(
    page_title="Smart CV Pro | AI-Powered Resume Analyzer",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Injected Premium Dark Theme with CSS Animations
st.markdown("""
<style>
    /* Google Outfit Font */
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Outfit', sans-serif;
        background-color: #0F172A !important;
        color: #F8FAFC !important;
    }
    
    /* Sidebar premium styling overrides */
    section[data-testid="stSidebar"] {
        background-color: #1E293B !important;
        border-right: 1px solid #334155 !important;
    }
    section[data-testid="stSidebar"] * {
        color: #FFFFFF !important;
    }
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] .stRadio label,
    section[data-testid="stSidebar"] .stSelectbox label,
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] span,
    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3,
    section[data-testid="stSidebar"] div {
        color: #FFFFFF !important;
    }
    
    /* Header brand layouts */
    .saas-title {
        background: linear-gradient(135deg, #818CF8 0%, #38BDF8 50%, #34D399 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 700;
        font-size: 3.2rem;
        margin-bottom: 0px;
        letter-spacing: -0.02em;
    }
    
    .saas-subtitle {
        color: #818CF8;
        font-size: 1.35rem;
        font-weight: 600;
        margin-top: 2px;
        margin-bottom: 30px;
        letter-spacing: 0.05em;
        text-transform: uppercase;
    }
    
    /* Keyframes for fluid fadeInUp entrance animations */
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    /* SaaS Premium Cards */
    .saas-card {
        background-color: #1E293B;
        border: 1px solid #334155;
        border-radius: 16px;
        padding: 24px;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.4);
        margin-bottom: 20px;
        animation: fadeInUp 0.5s ease-out forwards;
        transition: transform 0.3s cubic-bezier(0.25, 0.8, 0.25, 1), border-color 0.3s;
    }
    .saas-card:hover {
        transform: translateY(-4px);
        border-color: #6366F1;
        box-shadow: 0 20px 25px -5px rgba(99, 102, 241, 0.15);
    }
    
    .saas-metric-value {
        font-size: 2.3rem;
        font-weight: 700;
        color: #F8FAFC;
    }
    .saas-metric-label {
        font-size: 0.85rem;
        font-weight: 600;
        color: #94A3B8;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin-top: 4px;
    }
    
    /* Structured link profiles cards */
    .link-card {
        background: #111827;
        border: 1px solid #334155;
        border-radius: 10px;
        padding: 12px 16px;
        display: flex;
        align-items: center;
        margin-bottom: 10px;
    }
    
    /* Badge styling */
    .tag-present {
        display: inline-block;
        background-color: rgba(16, 185, 129, 0.15);
        color: #34D399;
        font-size: 0.8rem;
        font-weight: 600;
        padding: 6px 12px;
        border-radius: 30px;
        margin: 4px;
        border: 1px solid rgba(16, 185, 129, 0.3);
    }
    .tag-missing {
        display: inline-block;
        background-color: rgba(245, 158, 11, 0.15);
        color: #FBBF24;
        font-size: 0.8rem;
        font-weight: 600;
        padding: 6px 12px;
        border-radius: 30px;
        margin: 4px;
        border: 1px solid rgba(245, 158, 11, 0.3);
    }
    .tag-soft {
        display: inline-block;
        background-color: rgba(59, 130, 246, 0.15);
        color: #60A5FA;
        font-size: 0.8rem;
        font-weight: 600;
        padding: 6px 12px;
        border-radius: 30px;
        margin: 4px;
        border: 1px solid rgba(59, 130, 246, 0.3);
    }
    .tag-verb {
        display: inline-block;
        background-color: rgba(167, 139, 250, 0.15);
        color: #A78BFA;
        font-size: 0.8rem;
        font-weight: 600;
        padding: 6px 12px;
        border-radius: 30px;
        margin: 4px;
        border: 1px solid rgba(167, 139, 250, 0.3);
    }
    
    /* Strengths and Weaknesses Insights Card */
    .saas-strength-box {
        background-color: rgba(16, 185, 129, 0.08);
        border-left: 4px solid #10B981;
        padding: 16px;
        border-radius: 0 12px 12px 0;
        margin-bottom: 12px;
        font-size: 0.95rem;
    }
    .saas-weakness-box {
        background-color: rgba(239, 68, 68, 0.08);
        border-left: 4px solid #EF4444;
        padding: 16px;
        border-radius: 0 12px 12px 0;
        margin-bottom: 12px;
        font-size: 0.95rem;
    }
    
    /* Tab anim entrance overrides */
    div[data-baseweb="tab-panel"] {
        animation: fadeInUp 0.4s ease-out forwards;
    }
    
    /* Streamlit metrics layout modifications */
    div[data-testid="stMetricValue"] {
        color: #F8FAFC !important;
    }
</style>
""", unsafe_allow_html=True)

# ================= SIDEBAR ROUTING =================
with st.sidebar:
    st.markdown("<h2 style='text-align: center; color: #818CF8;'>🤖 Smart CV Pro</h2>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; font-size: 0.85rem; color: #94A3B8;'>AI-Powered Resume Analyzer</p>", unsafe_allow_html=True)
    st.markdown("<hr style='border-color: #334155; margin: 15px 0;'>", unsafe_allow_html=True)
    
    menu_selection = st.radio(
        "DASHBOARD NAVIGATION",
        [
            "📊 Analytics Dashboard",
            "📚 Domain Dictionary",
            "🎓 Roadmap & Careers",
            "💡 Optimization Handbook"
        ]
    )
    
    st.markdown("<hr style='border-color: #334155; margin: 25px 0;'>", unsafe_allow_html=True)
    st.markdown("### 🏛️ Advanced Architecture")
    st.info("""
    - **Engine**: 3-Stage Cascaded Parser (PyPDF + pdfplumber + OCR Fallback).
    - **Classifier**: TF-IDF & Cosine Vector Match matching against 8 profiles.
    - **Security**: Local Sandbox. Text processing occurs entirely in client memory.
    """)
    
    st.markdown("<p style='text-align: center; font-size: 0.75rem; color: #64748B; margin-top: 30px;'>Production-Ready Portfolio Tool</p>", unsafe_allow_html=True)


# ================= ANALYTICS DASHBOARD PAGE =================
if menu_selection == "📊 Analytics Dashboard":
    st.markdown("<h1 class='saas-title'>Smart CV Pro</h1>", unsafe_allow_html=True)
    st.markdown("<p class='saas-subtitle'>AI-Powered Resume Analyzer</p>", unsafe_allow_html=True)
    
    col_upload, col_sample = st.columns([2, 1])
    
    uploaded_file = None
    extracted_raw = ""
    
    with col_upload:
        uploaded_file = st.file_uploader(
            "Upload Resume (PDF or Plain TXT formats)", 
            type=["pdf", "txt"],
            help="Supports digital text resumes and scanned image PDFs (Tesseract OCR fallback)."
        )
        
    with col_sample:
        st.markdown("<p style='font-size:0.95rem; font-weight:600; color:#CBD5E1; margin-bottom:8px;'>⚡ Instant System Testing</p>", unsafe_allow_html=True)
        st.write("Click below to test our parsing speeds and vector calculations instantly utilizing a pre-designed resume.")
        if st.button("👉 Load Sample Resume Text", use_container_width=True):
            try:
                with open("sample_resume.txt", "r") as f:
                    extracted_raw = f.read()
                st.toast("Sample software resume loaded successfully!", icon="🔥")
            except Exception as e:
                st.error(f"Could not load sample file: {e}")

    # Process File Uploads
    if uploaded_file is not None:
        file_ext = uploaded_file.name.split(".")[-1].lower()
        if file_ext == "pdf":
            try:
                with st.spinner("Extracting text via multi-stage digital parsers..."):
                    extracted_raw, extraction_method = helper.extract_text_from_pdf(uploaded_file)
                    st.toast(f"Parsed successfully using {extraction_method}!", icon="🎯")
            except helper.OCRNotFoundError as e:
                st.error(f"⚠️ **Scanned Image Detected**: {e}")
            except Exception as e:
                st.error(f"⚠️ **Extraction Failed**: {e}")
        elif file_ext == "txt":
            try:
                extracted_raw = uploaded_file.read().decode("utf-8")
                st.toast("Parsed text resume successfully!", icon="📄")
            except Exception as e:
                st.error(f"Could not load TXT file: {e}")
                
    # Run AI Analysis when text is loaded
    if extracted_raw:
        with st.expander("🔍 View Parsed Plaintext Resume"):
            st.text_area("Extracted Plaintext", value=extracted_raw, height=200, disabled=True)
            
        if st.button("✨ Run Deep Assessment", type="primary", use_container_width=True):
            with st.spinner("Analyzing resume content, mapping skills distribution, and scoring compatibility..."):
                
                # 1. Cleaner, Contact Extractor & ML Classifier
                cleaned_text = helper.clean_text(extracted_raw)
                contact_details = helper.extract_contact_details(extracted_raw)
                predicted_domain, similarity_scores = helper.classify_domain_ml(cleaned_text)
                
                # 2. Text Parsing Modules
                tech_skills = helper.detect_skills(cleaned_text)
                soft_skills = helper.detect_soft_skills(cleaned_text)
                action_verbs = helper.detect_action_verbs(cleaned_text)
                structure = helper.analyze_structure(cleaned_text)
                exp_level = helper.detect_experience_level(cleaned_text)
                
                # 3. Dynamic metrics
                word_count = len(extracted_raw.split())
                ats_score, strength_score, ats_breakdown = helper.calculate_advanced_metrics(
                    tech_skills, soft_skills, structure, action_verbs, extracted_raw, predicted_domain, contact_details
                )
                
                # 4. Strengths, Weaknesses, and Skill Gaps
                strengths, weaknesses = helper.extract_insights(
                    structure, tech_skills, soft_skills, action_verbs, word_count, predicted_domain, contact_details
                )
                missing_skills = helper.get_missing_skills(tech_skills[predicted_domain], predicted_domain)
                skill_dist = helper.get_skill_distribution(tech_skills)
                resume_summary = helper.generate_resume_summary(cleaned_text, predicted_domain, exp_level)
                
                # Cache results in Session State
                st.session_state['analysis_active'] = True
                st.session_state['raw_text'] = extracted_raw
                st.session_state['cleaned'] = cleaned_text
                st.session_state['contact_details'] = contact_details
                st.session_state['predicted_domain'] = predicted_domain
                st.session_state['similarity_scores'] = similarity_scores
                st.session_state['tech_skills'] = tech_skills
                st.session_state['soft_skills'] = soft_skills
                st.session_state['action_verbs'] = action_verbs
                st.session_state['structure'] = structure
                st.session_state['exp_level'] = exp_level
                st.session_state['word_count'] = word_count
                st.session_state['ats_score'] = ats_score
                st.session_state['strength_score'] = strength_score
                st.session_state['ats_breakdown'] = ats_breakdown
                st.session_state['strengths'] = strengths
                st.session_state['weaknesses'] = weaknesses
                st.session_state['missing_skills'] = missing_skills
                st.session_state['skill_dist'] = skill_dist
                st.session_state['resume_summary'] = resume_summary
                
                st.success("Deep Analysis Completed!")

    # Display Dashboard Results if Active
    if st.session_state.get('analysis_active', False):
        
        # Pull cached data
        ats_score = st.session_state['ats_score']
        strength_score = st.session_state['strength_score']
        predicted_domain = st.session_state['predicted_domain']
        exp_level = st.session_state['exp_level']
        word_count = st.session_state['word_count']
        similarity_scores = st.session_state['similarity_scores']
        tech_skills = st.session_state['tech_skills']
        soft_skills = st.session_state['soft_skills']
        action_verbs = st.session_state['action_verbs']
        structure = st.session_state['structure']
        strengths = st.session_state['strengths']
        weaknesses = st.session_state['weaknesses']
        missing_skills = st.session_state['missing_skills']
        skill_dist = st.session_state['skill_dist']
        resume_summary = st.session_state['resume_summary']
        ats_breakdown = st.session_state['ats_breakdown']
        contact_details = st.session_state['contact_details']
        raw_text = st.session_state['raw_text']
        
        st.markdown("<h3 style='margin-top: 30px; margin-bottom: 20px; color: #818CF8;'>📊 Audit Overview & Metrics</h3>", unsafe_allow_html=True)
        
        # High-Fidelity SaaS KPI metrics
        metric_cols = st.columns(4)
        
        with metric_cols[0]:
            st.markdown(f"""
            <div class="saas-card" style="text-align: center;">
                <div class="saas-metric-value">{ats_score}%</div>
                <div class="saas-metric-label">ATS Compatibility</div>
            </div>
            """, unsafe_allow_html=True)
            
        with metric_cols[1]:
            st.markdown(f"""
            <div class="saas-card" style="text-align: center;">
                <div class="saas-metric-value" style="color: #60A5FA; font-size: 1.45rem; line-height: 2.2rem;">{predicted_domain}</div>
                <div class="saas-metric-label">Primary Career Track</div>
            </div>
            """, unsafe_allow_html=True)
            
        with metric_cols[2]:
            st.markdown(f"""
            <div class="saas-card" style="text-align: center;">
                <div class="saas-metric-value" style="color: #34D399; font-size: 1.35rem; line-height: 2.2rem;">{exp_level}</div>
                <div class="saas-metric-label">Candidate Level</div>
            </div>
            """, unsafe_allow_html=True)
            
        with metric_cols[3]:
            st.markdown(f"""
            <div class="saas-card" style="text-align: center;">
                <div class="saas-metric-value">{word_count}</div>
                <div class="saas-metric-label">Total Word Count</div>
            </div>
            """, unsafe_allow_html=True)
            
        # Dashboard Detailed Tabs
        tab_summary, tab_skills, tab_gaps, tab_ats, tab_insights, tab_careers, tab_download = st.tabs([
            "📄 Resume Summary",
            "🛠️ Tech & Soft Skills",
            "⚠️ Missing Skill Gaps",
            "📈 ATS Audit & Score",
            "💡 Quality Insights",
            "💼 Career Advisories",
            "📥 Download Center"
        ])
        
        # 1. RESUME SUMMARY TAB (Featuring Contact Details)
        with tab_summary:
            st.markdown("#### 📄 Executive Resume Summary")
            st.write(resume_summary)
            
            st.markdown("<hr style='border-color: #334155; margin: 20px 0;'>", unsafe_allow_html=True)
            
            # Left block: Contact profiling grid / Right block: vector overlap matches
            c_info, c_overlaps = st.columns([1, 1.5])
            
            with c_info:
                st.markdown("##### 🗂️ Parsed Contact Details")
                st.write("Automated corporate parsers sweep headers looking for contact links. Here is what we extracted:")
                
                st.markdown(f"""
                <div class="link-card">
                    <span style="font-size:1.3rem; margin-right:12px;">📧</span>
                    <div>
                        <span style="font-size:0.75rem; color:#94A3B8; display:block; font-weight:600; text-transform:uppercase;">Email</span>
                        <span style="font-size:0.95rem; color:#F8FAFC; font-weight:500;">{contact_details['email']}</span>
                    </div>
                </div>
                
                <div class="link-card">
                    <span style="font-size:1.3rem; margin-right:12px;">📞</span>
                    <div>
                        <span style="font-size:0.75rem; color:#94A3B8; display:block; font-weight:600; text-transform:uppercase;">Phone</span>
                        <span style="font-size:0.95rem; color:#F8FAFC; font-weight:500;">{contact_details['phone']}</span>
                    </div>
                </div>
                
                <div class="link-card">
                    <span style="font-size:1.3rem; margin-right:12px;">💼</span>
                    <div>
                        <span style="font-size:0.75rem; color:#94A3B8; display:block; font-weight:600; text-transform:uppercase;">LinkedIn Profile</span>
                        <span style="font-size:0.95rem; color:#60A5FA; font-weight:500;">{contact_details['linkedin']}</span>
                    </div>
                </div>
                
                <div class="link-card">
                    <span style="font-size:1.3rem; margin-right:12px;">💻</span>
                    <div>
                        <span style="font-size:0.75rem; color:#94A3B8; display:block; font-weight:600; text-transform:uppercase;">GitHub Portfolio</span>
                        <span style="font-size:0.95rem; color:#34D399; font-weight:500;">{contact_details['github']}</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
            with c_overlaps:
                st.markdown("##### 📈 ML Multi-Domain Matches Correlation")
                st.write("Percentage similarity mapping derived from scikit-learn TF-IDF vector overlays:")
                
                # Matplotlib horizontal bar chart representing domains
                df_scores = pd.DataFrame(list(similarity_scores.items()), columns=["Domain", "Similarity"]).sort_values(by="Similarity", ascending=True)
                
                fig, ax = plt.subplots(figsize=(5.5, 3.4), facecolor='#1E293B')
                ax.set_facecolor('#1E293B')
                
                colors = ['#475569'] * len(df_scores)
                # Primary track pop
                for idx, domain in enumerate(df_scores['Domain']):
                    if domain == predicted_domain:
                        colors[idx] = '#6366F1'
                        
                bars = ax.barh(df_scores['Domain'], df_scores['Similarity'], color=colors, height=0.55)
                
                # Formatting Matplotlib
                ax.spines['top'].set_visible(False)
                ax.spines['right'].set_visible(False)
                ax.spines['left'].set_color('#475569')
                ax.spines['bottom'].set_color('#475569')
                ax.tick_params(colors='#F8FAFC', labelsize=8)
                ax.set_xlabel("TF-IDF Vector Correlation Score (%)", color='#F8FAFC', fontsize=8, fontweight='semibold')
                
                for bar in bars:
                    w = bar.get_width()
                    ax.text(w + 0.8, bar.get_y() + bar.get_height()/2, f'{w:.1f}%', 
                            va='center', ha='left', fontsize=8, color='#F8FAFC', fontweight='bold')
                
                plt.tight_layout()
                st.pyplot(fig)
            
        # 2. TECH & SOFT SKILLS TAB
        with tab_skills:
            st.markdown("#### 🛠️ Tech & Soft Skills Mapping")
            st.write("Matched keywords are grouped below. The pie chart displays proportional distributions of matched technologies:")
            
            col_list, col_pie = st.columns([1, 1])
            
            with col_list:
                st.markdown("##### 💻 Detected Skills by Category")
                
                # Show parsed tech skills
                has_tech = False
                for dom, skills in tech_skills.items():
                    if skills:
                        has_tech = True
                        marker = "⭐ " if dom == predicted_domain else "• "
                        st.markdown(f"**{marker}{dom} ({len(skills)})**")
                        badges = "".join([f'<span class="tag-present">{s}</span>' for s in skills])
                        st.markdown(f'<div style="margin-bottom: 12px;">{badges}</div>', unsafe_allow_html=True)
                        
                if not has_tech:
                    st.warning("No standard domain keywords detected. Adjust your resume phrasing to include target tools.")
                    
                st.markdown("##### 🤝 Detected Interpersonal Soft Skills")
                if soft_skills:
                    badges_soft = "".join([f'<span class="tag-soft">{s}</span>' for s in soft_skills])
                    st.markdown(f'<div style="margin-bottom: 12px;">{badges_soft}</div>', unsafe_allow_html=True)
                else:
                    st.info("No soft skills found. Add keywords representing communication, teamwork, or leadership.")
                    
            with col_pie:
                st.markdown("##### 📊 Skills Category Proportions")
                if skill_dist:
                    # Matplotlib Pie chart
                    labels = list(skill_dist.keys())
                    sizes = list(skill_dist.values())
                    
                    fig_pie, ax_pie = plt.subplots(figsize=(4, 4), facecolor='#1E293B')
                    ax_pie.set_facecolor('#1E293B')
                    
                    color_set = ['#6366F1', '#38BDF8', '#34D399', '#FBBF24', '#EF4444', '#A78BFA', '#EC4899', '#14B8A6']
                    curated_colors = color_set[:len(labels)]
                    
                    wedges, texts, autotexts = ax_pie.pie(
                        sizes, 
                        labels=labels, 
                        autopct='%1.1f%%', 
                        startangle=140, 
                        colors=curated_colors,
                        textprops=dict(color="#F8FAFC", fontsize=8)
                    )
                    
                    # Highlight labels
                    for autotext in autotexts:
                        autotext.set_fontweight('bold')
                        
                    plt.tight_layout()
                    st.pyplot(fig_pie)
                else:
                    st.info("Insufficient skills to generate proportional distribution.")
                    
        # 3. MISSING SKILL GAPS TAB
        with tab_gaps:
            st.markdown(f"#### ⚠️ Skill Gap Assessment for {predicted_domain.upper()}")
            st.write("Hiring managers and ATS filters look for keyword overlap. Incorporate these highly requested skills naturally into your resume to pass the initial screening:")
            
            if missing_skills:
                badges_missing = "".join([f'<span class="tag-missing">{s}</span>' for s in missing_skills])
                st.markdown(f'<div style="margin-bottom: 25px;">{badges_missing}</div>', unsafe_allow_html=True)
                
                st.markdown("##### 📚 Recommended Skill-Up Roadmap")
                domain_roadmap = skill_data.CAREER_RECOMMENDATIONS[predicted_domain]["roadmap"]
                for i, step in enumerate(domain_roadmap, 1):
                    st.markdown(f"""
                    <div style="background-color: #1E293B; border-left: 4px solid #F59E0B; padding: 15px; border-radius: 0 8px 8px 0; margin-bottom: 12px; border: 1px solid #334155; border-left: 4px solid #F59E0B;">
                        <strong>Phase {i}</strong>
                        <p style="margin: 4px 0 0 0; color: #94A3B8;">{step}</p>
                    </div>
                    """, unsafe_allow_html=True)
            else:
                st.success("Congratulations! Your resume covers all high-priority technical tools defined for this domain.")
                
        # 4. ATS COMPATIBILITY TAB (Circular Score Indicator)
        with tab_ats:
            st.markdown("#### 📈 ATS Compatibility & Parameters Audit")
            
            c_score, c_param = st.columns([1, 1.2])
            
            with c_score:
                st.markdown("##### Circular Score Indicator")
                
                # Circular Donut Chart using Matplotlib
                fig_donut, ax_donut = plt.subplots(figsize=(3, 3), facecolor='#1E293B', subplot_kw=dict(aspect="equal"))
                ax_donut.set_facecolor('#1E293B')
                
                data_donut = [ats_score, 100 - ats_score]
                wedges, texts = ax_donut.pie(
                    data_donut, 
                    colors=["#6366F1", "#334155"], 
                    startangle=90
                )
                plt.setp(wedges, width=0.22, edgecolor="none")
                
                ax_donut.text(0, 0, f"{ats_score}%", ha="center", va="center", fontsize=24, color="#F8FAFC", fontweight="bold")
                plt.tight_layout()
                st.pyplot(fig_donut)
                
            with c_param:
                st.markdown("##### Scoring Parameters Breakdown")
                st.write("We score ATS compatibility based on standard structural parameters and content density weights:")
                
                for param, val in ats_breakdown.items():
                    max_pts = 40 if "Technical" in param else (30 if "Section" in param else 15)
                    st.write(f"**{param}** ({val} / {max_pts} pts)")
                    st.progress(val / max_pts)
                    
            st.markdown("<hr style='border-color: #334155; margin: 20px 0;'>", unsafe_allow_html=True)
            st.markdown("##### 🔍 Structural Header Audit Checklist")
            st.write("Hiring tools depend on clean section layouts. Ensure standard section labels are matched:")
            
            audit_cols = st.columns(len(structure))
            for i, (section, found) in enumerate(structure.items()):
                sec_name = section.replace("_", " ").title()
                with audit_cols[i]:
                    if found:
                        st.success(f"✓ {sec_name}")
                    else:
                        st.error(f"✗ {sec_name}")
                        
        # 5. QUALITY INSIGHTS TAB
        with tab_insights:
            st.markdown("#### 💡 Resume Content Quality Insights")
            
            col_bar, col_blank = st.columns([1.5, 1])
            with col_bar:
                st.write(f"**Overall Resume Content Strength: {strength_score} / 100**")
                st.progress(strength_score / 100)
                st.write("Content strength evaluates qualitative criteria: contact details verification, action verbs density, and structural layout weights.")
                
            st.markdown("<hr style='border-color: #334155; margin: 20px 0;'>", unsafe_allow_html=True)
            
            col_ins1, col_ins2 = st.columns(2)
            with col_ins1:
                st.markdown("##### 🟢 Core Strengths")
                for strength in strengths:
                    st.markdown(f"<div class='saas-strength-box'><strong>✓</strong> {strength}</div>", unsafe_allow_html=True)
            with col_ins2:
                st.markdown("##### 🔴 Areas of Improvement")
                if weaknesses:
                    for weakness in weaknesses:
                        st.markdown(f"<div class='saas-weakness-box'><strong>!</strong> {weakness}</div>", unsafe_allow_html=True)
                else:
                    st.success("Your formatting and content layout meets all professional standard parameters!")
                    
            # Action Verbs
            st.markdown("##### ⚡ Active Achievement Verbs Found")
            st.write("Outcomes-based sentences depend on standard active words. Identified action verbs in your CV:")
            if action_verbs:
                badges_verbs = "".join([f'<span class="tag-verb">{v}</span>' for v in action_verbs])
                st.markdown(f'<div style="margin-top: 5px;">{badges_verbs}</div>', unsafe_allow_html=True)
            else:
                st.warning("We found no active achievement verbs (e.g. 'Engineered', 'Optimized'). Shift bullet descriptions to focus on outcomes.")
                
        # 6. CAREER ADVISORIES TAB
        with tab_careers:
            st.markdown(f"#### 💼 Career Advisories & Roles Recommendations")
            
            domain_career = skill_data.CAREER_RECOMMENDATIONS[predicted_domain]
            
            st.markdown(f"##### Recommended Job Roles for {predicted_domain}")
            st.write("Based on technical keywords matched, you exhibit high alignment for the following professional roles:")
            
            jobs_html = "".join([f'<span class="tag-soft" style="font-size: 0.9rem; padding: 8px 16px;">{job}</span>' for job in domain_career["jobs"]])
            st.markdown(f'<div style="margin-bottom: 25px;">{jobs_html}</div>', unsafe_allow_html=True)
            
            st.markdown("##### 📚 Recommended Online Study Materials")
            st.write("Vetted online courses to help bridge target skill gaps:")
            
            for res in domain_career["learning_resources"]:
                st.markdown(f"""
                <div style="background-color: #1E293B; border: 1px solid #334155; padding: 15px; border-radius: 8px; margin-bottom: 10px; display: flex; align-items: center;">
                    <span style="font-size: 1.5rem; margin-right: 15px;">🎓</span>
                    <div>
                        <span style="font-weight: 600; color: #F8FAFC; display: block;">{res.split(':')[0]}</span>
                        <span style="color: #94A3B8; font-size: 0.9rem;">{res.split(':')[1] if len(res.split(':')) > 1 else 'Vetted educational resource'}</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
        # 7. DOWNLOAD CENTER TAB
        with tab_download:
            st.markdown("#### 📥 Audit Report Center")
            st.write("Download the comprehensive performance and audit report to review offline or share in your project portfolios:")
            
            flat_tech = []
            for d, sks in tech_skills.items():
                flat_tech.extend(sks)
            flat_tech = list(set(flat_tech))
            
            report_text = helper.generate_report_text(
                filename="Resume_Audit_Report.txt",
                primary_domain=predicted_domain,
                scores_dict=similarity_scores,
                ats_score=ats_score,
                strength_score=strength_score,
                score_breakdown=ats_breakdown,
                exp_level=exp_level,
                present_tech_skills=flat_tech,
                missing_skills=missing_skills,
                soft_skills=soft_skills,
                strengths=strengths,
                weaknesses=weaknesses,
                action_verbs=action_verbs,
                contact_details=contact_details
            )
            
            st.text_area("Audit Report Preview", value=report_text, height=350, disabled=True)
            
            st.download_button(
                label="📥 Download Detailed Performance Report (TXT)",
                data=report_text,
                file_name=f"SmartCV_Audit_{predicted_domain.replace(' ', '')}_Report.txt",
                mime="text/plain",
                use_container_width=True
            )

    else:
        # Default placeholder when no analysis has been active
        st.markdown("<hr style='border-color: #334155; margin: 40px 0;'>", unsafe_allow_html=True)
        st.markdown("""
        <div style="text-align: center; padding: 50px 20px; border: 2px dashed #334155; border-radius: 16px; background-color: #1E293B;">
            <span style="font-size: 3.5rem;">📄</span>
            <h3 style="margin-top: 15px; color: #F8FAFC;">Upload Your Resume or Load Sample Text</h3>
            <p style="color: #94A3B8; max-width: 500px; margin: 6px auto 0 auto; font-size: 0.95rem;">
                Select your CV document above, then trigger "Run Deep Assessment" to compute your ATS compatibility score, strengths, and roadmap parameters.
            </p>
        </div>
        """, unsafe_allow_html=True)


# ================= DOMAIN DICTIONARY PAGE =================
elif menu_selection == "📚 Domain Dictionary":
    st.markdown("<h1 class='saas-title'>Smart CV Pro</h1>", unsafe_allow_html=True)
    st.markdown("<p class='saas-subtitle'>Domain Skill Dictionary</p>", unsafe_allow_html=True)
    
    st.write("Ensure exact spellings are matched on your CV so parsers index your tech stack cleanly:")
    
    selected_dict_domain = st.selectbox("Select Domain to Inspect", list(skill_data.SKILLS_DB.keys()))
    
    col_dict_desc, col_dict_keywords = st.columns([1, 1.5])
    
    with col_dict_desc:
        domain_info = skill_data.CAREER_RECOMMENDATIONS.get(selected_dict_domain, {})
        st.markdown(f"### {selected_dict_domain}")
        st.write(domain_info.get("description", ""))
        st.info("💡 **AATS Hack**: Make sure you have at least 6-8 of the keywords on the right integrated in your Projects or Skills section to verify competence.")
        
    with col_dict_keywords:
        st.markdown("#### Tracked Technical Keywords")
        tracked_skills = skill_data.SKILLS_DB[selected_dict_domain]
        skills_f = [s.upper() if len(s) <= 3 else s.title() for s in tracked_skills]
        
        badges_dict = "".join([f'<span class="tag-present">{s}</span>' for s in skills_f])
        st.markdown(f'<div style="background-color: #1E293B; border: 1px solid #334155; padding: 25px; border-radius: 12px; max-height: 400px; overflow-y: auto;">{badges_dict}</div>', unsafe_allow_html=True)


# ================= ROADMAP & CAREERS PAGE =================
elif menu_selection == "🎓 Roadmap & Careers":
    st.markdown("<h1 class='saas-title'>Smart CV Pro</h1>", unsafe_allow_html=True)
    st.markdown("<p class='saas-subtitle'>Dynamic Career Roadmaps</p>", unsafe_allow_html=True)
    
    cached_domain = st.session_state.get('predicted_domain', "AI/ML")
    st.write("Below is the roadmap generated for your profile. You can also manually review other roadmaps:")
    
    selected_rm_domain = st.selectbox(
        "Select Roadmap Track", 
        list(skill_data.SKILLS_DB.keys()), 
        index=list(skill_data.SKILLS_DB.keys()).index(cached_domain)
    )
    
    road_data = skill_data.CAREER_RECOMMENDATIONS[selected_rm_domain]
    
    col_steps, col_res = st.columns(2)
    
    with col_steps:
        st.markdown(f"### 📈 Step-by-Step {selected_rm_domain} Curricula")
        for i, step in enumerate(road_data["roadmap"], 1):
            st.markdown(f"""
            <div style="background-color: #1E293B; border-left: 4px solid #6366F1; padding: 15px; border-radius: 0 8px 8px 0; margin-bottom: 12px; border: 1px solid #334155; border-left: 4px solid #6366F1;">
                <span style="font-weight: bold; color: #818CF8; font-size: 1.05rem;">Phase {i}</span>
                <p style="margin: 4px 0 0 0; color: #94A3B8; font-size: 0.95rem;">{step}</p>
            </div>
            """, unsafe_allow_html=True)
            
    with col_res:
        st.markdown("### 📚 Curated Learning Materials")
        st.write("Acquire core capabilities using these highly popular courses and textbooks:")
        
        for res in road_data["learning_resources"]:
            st.markdown(f"""
            <div style="background-color: #1E293B; border: 1px solid #334155; padding: 15px; border-radius: 8px; margin-bottom: 10px; display: flex; align-items: center;">
                <span style="font-size: 1.5rem; margin-right: 15px;">🎓</span>
                <div>
                    <span style="font-weight: 600; color: #F8FAFC; display: block;">{res.split(':')[0]}</span>
                    <span style="color: #94A3B8; font-size: 0.9rem;">{res.split(':')[1] if len(res.split(':')) > 1 else 'Free educational resource'}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)


# ================= OPTIMIZATION HANDBOOK PAGE =================
elif menu_selection == "💡 Optimization Handbook":
    st.markdown("<h1 class='saas-title'>Smart CV Pro</h1>", unsafe_allow_html=True)
    st.markdown("<p class='saas-subtitle'>ATS & Resume Writing Handbook</p>", unsafe_allow_html=True)
    
    st.write("Over 75% of CV documents are filtered out automatically before reaching a recruiter. Optimize your document layout using these foundational guidelines:")
    
    for tip in skill_data.RESUME_TIPS:
        st.markdown(f"""
        <div style="background-color: #1E293B; border: 1px solid #334155; padding: 20px; border-radius: 12px; margin-bottom: 15px;">
            <h4 style="color: #818CF8; margin-bottom: 5px; font-weight: 600;">⭐ {tip['title']}</h4>
            <p style="margin: 0; color: #94A3B8; font-size: 0.95rem;">{tip['description']}</p>
        </div>
        """, unsafe_allow_html=True)
        
    st.markdown("<hr style='border-color: #334155; margin: 30px 0;'>", unsafe_allow_html=True)
    st.markdown("### ⚡ Impact Action Verbs Directory")
    st.write("Replace passive duties (like 'assisted with', 'responsible for') with these high-value, active outcome-based verbs:")
    
    verb_cols = st.columns(3)
    
    with verb_cols[0]:
        st.markdown("**Engineering & Execution**")
        st.write("- Engineered\n- Architected\n- Programmed\n- Migrated\n- Automated\n- Optimized\n- Deployed\n- Streamlined")
        
    with verb_cols[1]:
        st.markdown("**Leadership & Creation**")
        st.write("- Spearheaded\n- Pioneered\n- Formulated\n- Mentored\n- Coordinated\n- Established\n- Built\n- Structured")
        
    with verb_cols[2]:
        st.markdown("**Analysis & Verification**")
        st.write("- Quantified\n- Forecasted\n- Audited\n- Evaluated\n- Tracked\n- Modeled\n- Designed\n- Validated")
