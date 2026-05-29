# helper.py
# Advanced Resume Parser & Enterprise-Grade NLP Analysis Engine.
# Features a robust 3-stage PDF text extractor, contact details regex extractor (email, phone, LinkedIn, GitHub),
# action verb density analyzer, TF-IDF career matching, and ATS structural audits.

import re
import pdfplumber
import pypdf
from PIL import Image
import pandas as pd
from datetime import datetime
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import nltk
from nltk.corpus import stopwords

# Optional imports handled gracefully
try:
    import pytesseract
except ImportError:
    pytesseract = None

from skill_data import SKILLS_DB, SOFT_SKILLS, SECTION_HEADERS, ACTION_VERBS, CAREER_RECOMMENDATIONS

# Handle NLTK downloads quietly and robustly
try:
    nltk.download('stopwords', quiet=True)
    stop_words = set(stopwords.words('english'))
except Exception:
    stop_words = {
        'i', 'me', 'my', 'myself', 'we', 'our', 'ours', 'ourselves', 'you', "you're", "you've", "you'll", "you'd",
        'your', 'yours', 'yourself', 'yourselves', 'he', 'him', 'his', 'himself', 'she', "she's", 'her', 'hers',
        'herself', 'it', "it's", 'its', 'itself', 'they', 'them', 'their', 'theirs', 'themselves', 'what', 'which',
        'who', 'whom', 'this', 'that', "that'll", 'these', 'those', 'am', 'is', 'are', 'was', 'were', 'be', 'been',
        'being', 'have', 'has', 'had', 'having', 'do', 'does', 'did', 'doing', 'a', 'an', 'the', 'and', 'but', 'if',
        'or', 'because', 'as', 'until', 'while', 'of', 'at', 'by', 'for', 'with', 'about', 'against', 'between',
        'into', 'through', 'during', 'before', 'after', 'above', 'below', 'to', 'from', 'up', 'down', 'in', 'out',
        'on', 'off', 'over', 'under', 'again', 'further', 'then', 'once', 'here', 'there', 'when', 'where', 'why',
        'how', 'all', 'any', 'both', 'each', 'few', 'more', 'most', 'other', 'some', 'such', 'no', 'nor', 'not',
        'only', 'own', 'same', 'so', 'than', 'too', 'very', 's', 't', 'can', 'will', 'just', 'don', "don't", 'should',
        "should've", 'now', 'd', 'll', 'm', 'o', 're', 've', 'y', 'ain', 'aren', "aren't", 'couldn', "couldn't",
        'didn', "didn't", 'doesn', "doesn't", 'hadn', "hadn't", 'hasn', "hasn't", 'haven', "haven't", 'isn', "isn't",
        'ma', 'mightn', "mightn't", 'mustn', "mustn't", 'needn', "needn't", 'shan', "shan't", 'shouldn', "shouldn't",
        'wasn', "wasn't", 'weren', "weren't", 'won', "won't", 'wouldn', "wouldn't"
    }

class OCRNotFoundError(Exception):
    """Exception raised when OCR is required but Tesseract is not installed or configured."""
    pass

def extract_text_from_pdf(pdf_file) -> tuple[str, str]:
    """
    Robust 3-stage PDF text extraction engine:
    Stage 1: pdfplumber text extraction
    Stage 2: pypdf text extraction fallback
    Stage 3: pdfplumber page image conversion + Tesseract OCR fallback
    
    Returns: tuple (extracted_text, method_used)
    """
    text = ""
    method = "pdfplumber"

    # Stage 1: pdfplumber
    try:
        pdf_file.seek(0)
        with pdfplumber.open(pdf_file) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        print(f"pdfplumber extraction failed: {e}")

    # Stage 2: pypdf Fallback
    if len(text.strip()) < 100:
        text = ""
        method = "pypdf"
        try:
            pdf_file.seek(0)
            reader = pypdf.PdfReader(pdf_file)
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
        except Exception as e:
            print(f"pypdf extraction failed: {e}")

    # Stage 3: OCR Fallback (for scanned / image-only PDFs)
    if len(text.strip()) < 100:
        text = ""
        method = "pytesseract OCR"
        if pytesseract is None:
            raise OCRNotFoundError("Tesseract module not installed in Python environment.")
            
        try:
            pdf_file.seek(0)
            with pdfplumber.open(pdf_file) as pdf:
                # Limit OCR to first 3 pages to maintain rapid responses
                max_pages = min(len(pdf.pages), 3)
                for idx in range(max_pages):
                    page = pdf.pages[idx]
                    # Render page as PIL image directly (high resolution for OCR)
                    pil_img = page.to_image(resolution=150).original
                    # Perform OCR
                    ocr_text = pytesseract.image_to_string(pil_img)
                    if ocr_text:
                        text += ocr_text + "\n"
        except Exception as e:
            err_msg = str(e).lower()
            if "tesseract" in err_msg or "not found" in err_msg or "path" in err_msg:
                raise OCRNotFoundError(
                    "Tesseract binary was not found on your system PATH.\n"
                    "To read scanned resumes, please install Tesseract OCR on your computer, "
                    "or upload a standard digital text-based PDF/TXT file."
                )
            else:
                raise Exception(f"OCR processing failed: {e}")

    if len(text.strip()) < 50:
        raise ValueError("Could not extract enough text from the file. The file is empty or corrupt.")

    return text, method

def clean_text(text: str) -> str:
    """
    Cleans extracted resume text. Normalizes unicode characters, wipes extra spacing,
    replaces tabs/newlines, and cleans special formatting.
    """
    if not text:
        return ""
    # Lowercase
    text = text.lower()
    # Normalize unicode quote/dash characters
    text = text.replace('’', "'").replace('“', '"').replace('”', '"').replace('–', '-')
    # Replace tabs and newlines with spaces
    text = text.replace('\n', ' ').replace('\t', ' ')
    # Eliminate non-alphanumeric/essential characters
    text = re.sub(r'[^a-z0-9\s\.\-\+#@_:/]', ' ', text)
    # Wipe out double or extra spaces
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def extract_contact_details(raw_text: str) -> dict[str, str]:
    """
    Scans raw resume text using precise regular expressions to extract contact details:
    - Email
    - Phone number
    - LinkedIn URL
    - GitHub URL
    """
    details = {
        "email": "Not Found",
        "phone": "Not Found",
        "linkedin": "Not Found",
        "github": "Not Found"
    }
    
    # 1. Email Extraction
    email_match = re.search(r'\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b', raw_text)
    if email_match:
        details["email"] = email_match.group(0)
        
    # 2. Phone Extraction (handles multiple international patterns)
    phone_match = re.search(r'\b(?:\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b', raw_text)
    if phone_match:
        details["phone"] = phone_match.group(0)
        
    # 3. LinkedIn Link Extraction
    linkedin_match = re.search(r'\blinkedin\.com/in/[a-zA-Z0-9_-]+\b', raw_text, re.IGNORECASE)
    if linkedin_match:
        details["linkedin"] = "https://" + linkedin_match.group(0).lower()
        
    # 4. GitHub Link Extraction
    github_match = re.search(r'\bgithub\.com/[a-zA-Z0-9_-]+\b', raw_text, re.IGNORECASE)
    if github_match:
        details["github"] = "https://" + github_match.group(0).lower()
        
    return details

def classify_domain_ml(cleaned_text: str) -> tuple[str, dict[str, float]]:
    """
    Classifies the resume into one of the 8 tech domains using TF-IDF and Cosine Similarity.
    """
    domain_documents = {}
    for domain, skills in SKILLS_DB.items():
        # Duplicate domain keywords to boost vector representations
        domain_documents[domain] = " ".join(skills * 3)

    domains = list(domain_documents.keys())
    documents = [domain_documents[d] for d in domains] + [cleaned_text]

    vectorizer = TfidfVectorizer(stop_words=list(stop_words))
    tfidf_matrix = vectorizer.fit_transform(documents)

    resume_vector = tfidf_matrix[-1]
    domain_vectors = tfidf_matrix[:-1]
    
    similarities = cosine_similarity(resume_vector, domain_vectors)[0]

    # Scale matching strength
    scores = {}
    total_sim = sum(similarities)
    for i, domain in enumerate(domains):
        score_val = (similarities[i] / total_sim * 100) if total_sim > 0 else 0
        scores[domain] = round(score_val, 2)

    # Keyword fallback if similarity matches are completely zero
    if total_sim == 0:
        keyword_scores = {}
        for domain, skills in SKILLS_DB.items():
            matches = sum(1 for skill in skills if re.search(rf"\b{re.escape(skill)}\b", cleaned_text))
            keyword_scores[domain] = matches
        
        total_matches = sum(keyword_scores.values())
        if total_matches > 0:
            for domain in domains:
                scores[domain] = round((keyword_scores[domain] / total_matches * 100), 2)
        else:
            for domain in domains:
                scores[domain] = 12.5  # Equal split across 8 domains

    predicted_domain = max(scores, key=scores.get)
    return predicted_domain, scores

def detect_skills(cleaned_text: str) -> dict[str, list[str]]:
    """
    Matches keywords from SKILLS_DB using strict regex word boundaries.
    """
    detected = {}
    for domain, skills in SKILLS_DB.items():
        present = []
        for skill in skills:
            # Preserve special characters in skills like C++, C#, .NET
            if "++" in skill or "#" in skill or "." in skill:
                pattern = re.escape(skill)
            elif len(skill) <= 3 or " " not in skill:
                pattern = rf"\b{re.escape(skill)}\b"
            else:
                pattern = re.escape(skill)
                
            if re.search(pattern, cleaned_text):
                present.append(skill.upper() if len(skill) <= 3 else skill.title())
        detected[domain] = present
    return detected

def detect_soft_skills(cleaned_text: str) -> list[str]:
    """
    Matches soft skills inside the parsed text.
    """
    present_soft = []
    for skill in SOFT_SKILLS:
        pattern = rf"\b{re.escape(skill)}\b"
        if re.search(pattern, cleaned_text):
            present_soft.append(skill.title())
    return present_soft

def detect_experience_level(cleaned_text: str) -> str:
    """
    Determines experience level based on years-of-experience matches and professional titles:
    - Fresher (Entry Level): 0-1 years of experience
    - Intermediate (Mid-Level): 2-5 years of experience
    - Experienced (Senior Level): 5+ years of experience
    """
    senior_keywords = ["senior", "lead", "architect", "manager", "director", "head", "principal", "sr.", "sr"]
    junior_keywords = ["intern", "junior", "student", "graduate", "fresher", "entry level", "entry-level", "trainee", "jr.", "jr"]
    
    # Regex checks for year expressions: e.g. "5+ years", "3 yrs experience", "10 years"
    exp_matches = re.findall(r"\b(\d{1,2})\+?\s*(?:years?|yrs?)(?:\s*of)?\s*(?:experience|work)?\b", cleaned_text)
    
    max_years = 0
    if exp_matches:
        max_years = max([int(y) for y in exp_matches])

    senior_score = sum(1 for kw in senior_keywords if re.search(rf"\b{re.escape(kw)}\b", cleaned_text))
    junior_score = sum(1 for kw in junior_keywords if re.search(rf"\b{re.escape(kw)}\b", cleaned_text))

    if max_years >= 5 or (max_years >= 3 and senior_score > junior_score) or senior_score >= 4:
        return "Experienced (Senior Level)"
    elif max_years >= 2 or (max_years == 0 and senior_score > 0 and junior_score == 0):
        return "Intermediate (Mid-Level)"
    else:
        return "Fresher (Entry Level)"

def analyze_structure(cleaned_text: str) -> dict[str, bool]:
    """
    Checks for the presence of standard corporate resume headers.
    """
    structure = {}
    for section, keywords in SECTION_HEADERS.items():
        found = False
        for kw in keywords:
            if re.search(rf"\b{re.escape(kw)}\b", cleaned_text):
                found = True
                break
        structure[section] = found
    return structure

def detect_action_verbs(cleaned_text: str) -> list[str]:
    """
    Scans the text for high-impact action verbs.
    """
    found_verbs = []
    for verb in ACTION_VERBS:
        pattern = rf"\b{re.escape(verb)}\b"
        if re.search(pattern, cleaned_text):
            found_verbs.append(verb.title())
    return found_verbs

def calculate_advanced_metrics(
    tech_skills: dict[str, list[str]],
    soft_skills: list[str],
    structure: dict[str, bool],
    action_verbs: list[str],
    raw_text: str,
    primary_domain: str,
    contact_details: dict[str, str]
) -> tuple[int, int, dict[str, int]]:
    """
    Advanced multi-parameter score calculation:
    1. ATS Score (0-100): Weightings: Technical matching (40%), structure headers (30%), soft skills (15%), length (15%).
    2. Resume Content Strength Score (0-100): Contact completeness (25%), action verb usage (25%), projects/experience layout (25%), certifications/education depth (25%).
    
    Returns: (ats_score, strength_score, ats_breakdown)
    """
    # ====== ATS COMPATIBILITY SCORE (Max 100) ======
    primary_s_count = len(tech_skills.get(primary_domain, []))
    total_s_count = sum(len(sks) for sks in tech_skills.values())
    
    # 1. Tech score (Max 40)
    tech_score = 0
    if primary_s_count >= 6:
        tech_score = 40
    elif primary_s_count > 0:
        tech_score = 15 + (primary_s_count * 4.5)
    else:
        tech_score = min(total_s_count * 3.5, 30)
    tech_score = min(int(tech_score), 40)

    # 2. Structure score (Max 30)
    sections_matched = sum(1 for sec, present in structure.items() if present)
    struct_score = min(sections_matched * 5, 30)

    # 3. Soft Skills score (Max 15)
    soft_score = min(len(soft_skills) * 3, 15)

    # 4. Verbosity Word Count score (Max 15)
    word_count = len(raw_text.split())
    if 300 <= word_count <= 800:
        length_score = 15
    elif 150 <= word_count < 300 or 800 < word_count <= 1200:
        length_score = 10
    else:
        length_score = 5

    ats_score = int(tech_score + struct_score + soft_score + length_score)
    ats_score = min(ats_score, 100)

    ats_breakdown = {
        "Technical Skills Alignment": int(tech_score),
        "Section Header Compliance": int(struct_score),
        "Interpersonal Soft Skills": int(soft_score),
        "Text Length & Density Check": int(length_score)
    }

    # ====== RESUME STRENGTH SCORE (Max 100) ======
    # A. Contact completeness (Max 25): email, phone, LinkedIn, GitHub. 6.25 points each
    contact_points = 0
    if contact_details["email"] != "Not Found":
        contact_points += 6.25
    if contact_details["phone"] != "Not Found":
        contact_points += 6.25
    if contact_details["linkedin"] != "Not Found":
        contact_points += 6.25
    if contact_details["github"] != "Not Found":
        contact_points += 6.25
        
    # B. Action Verbs Score (Max 25): 5 points per unique verb, max 25
    verb_points = min(len(action_verbs) * 5, 25)

    # C. Project & Experience Layout (Max 25):
    # Having Experience section = 12.5 points, Project section = 12.5 points
    layout_points = 0
    if structure.get("experience", False):
        layout_points += 12.5
    if structure.get("projects", False):
        layout_points += 12.5

    # D. Education & Certificates Depth (Max 25):
    # Education section = 12.5 points, Certifications section = 12.5 points
    depth_points = 0
    if structure.get("education", False):
        depth_points += 12.5
    if structure.get("certifications", False):
        depth_points += 12.5

    strength_score = int(contact_points + verb_points + layout_points + depth_points)
    strength_score = min(strength_score, 100)

    return ats_score, strength_score, ats_breakdown

def extract_insights(
    structure: dict[str, bool],
    tech_skills: dict[str, list[str]],
    soft_skills: list[str],
    action_verbs: list[str],
    word_count: int,
    primary_domain: str,
    contact_details: dict[str, str]
) -> tuple[list[str], list[str]]:
    """
    Generates actionable resume insights, strengths, and weaknesses.
    """
    strengths = []
    weaknesses = []

    # 1. Structure Audit
    missing_sections = [sec.replace("_", " ").title() for sec, found in structure.items() if not found]
    if not missing_sections:
        strengths.append("Foundational formatting is excellent: All core sections (Contact, Skills, Experience, Education, Projects) are present.")
    elif len(missing_sections) <= 2:
        strengths.append("Decent structural format. Most traditional section blocks exist.")
        weaknesses.append(f"Missing core section blocks: {', '.join(missing_sections)}. Add these headers so ATS and human eyes can navigate quickly.")
    else:
        weaknesses.append(f"Severely fragmented layout. Missing critical section headers: {', '.join(missing_sections)}. Ensure standard resume labels are used.")

    # 2. Tech Skills matching
    primary_skills = tech_skills.get(primary_domain, [])
    if len(primary_skills) >= 6:
        strengths.append(f"Strong industry alignment: Identified {len(primary_skills)} high-demand technical keywords related to {primary_domain}.")
    elif len(primary_skills) >= 3:
        strengths.append(f"Baseline technical coverage: Mentions relevant {primary_domain} core tools.")
        weaknesses.append(f"Low domain-specific depth: Only {len(primary_skills)} skills matched for a {primary_domain} profile. Expand on specialized tools.")
    else:
        weaknesses.append(f"Critical skills gap: The resume lacks keyword representation in the predicted area of {primary_domain}. Add relevant packages and libraries.")

    # 3. Action Verbs
    if len(action_verbs) >= 6:
        strengths.append(f"Action-oriented writing style: Uses a good range of descriptive action verbs ({len(action_verbs)} detected) to describe achievements.")
    elif len(action_verbs) > 0:
        strengths.append("Achievements contain active verbs, making roles sound outcomes-driven.")
    else:
        weaknesses.append("Passive work descriptions: We detected no standard action verbs (e.g. 'Engineered', 'Optimized'). Shift bullet descriptions to active outcomes.")

    # 4. Word count checks
    if 300 <= word_count <= 800:
        strengths.append(f"Optimal resume verbosity: Word count ({word_count} words) is balanced and fits cleanly inside a single/double-page constraint.")
    elif word_count < 200:
        weaknesses.append(f"Resume content is extremely thin ({word_count} words). Expand on technical challenges, frameworks used, and measurable projects.")
    else:
        weaknesses.append(f"High resume verbosity ({word_count} words). Long resumes can lead to skimming. Condense bullet points and keep details highly concise.")

    # 5. Link checking
    if contact_details["linkedin"] == "Not Found":
        weaknesses.append("Missing professional networking link: Consider placing a direct hyperlinked LinkedIn profile URL in your contact header.")
    if contact_details["github"] == "Not Found" and primary_domain in ["AI/ML", "Web Development", "DevOps", "Cloud", "App Development"]:
        weaknesses.append("Missing code repository link: Technical profiles benefit immensely from a public GitHub portfolio. Add a GitHub link to showcase your codebase.")

    return strengths, weaknesses

def get_missing_skills(detected_skills_list: list[str], primary_domain: str) -> list[str]:
    """
    Finds skills from the target domain which were not found in the resume.
    """
    all_domain_skills = [s.upper() if len(s) <= 3 else s.title() for s in SKILLS_DB[primary_domain]]
    detected_upper = [s.upper() for s in detected_skills_list]
    
    missing = []
    for skill in all_domain_skills:
        if skill.upper() not in detected_upper:
            missing.append(skill)
            
    # Return top 8 key skills to prioritize learning
    return missing[:8]

def get_skill_distribution(tech_skills: dict[str, list[str]]) -> dict[str, int]:
    """
    Aggregates skill counts per domain category to build visualization profiles.
    """
    distribution = {}
    for domain, skills in tech_skills.items():
        if len(skills) > 0:
            distribution[domain] = len(skills)
    return distribution

def generate_resume_summary(cleaned_text: str, predicted_domain: str, exp_level: str) -> str:
    """
    Generates a professional, dynamic 3-4 sentence professional summary of the candidate's parsed profile.
    """
    # Check for degrees
    degree = "academic qualifications"
    if "bachelor" in cleaned_text or "b.s." in cleaned_text or "b.e." in cleaned_text:
        degree = "a Bachelor's degree in Computer Science/Engineering"
    elif "master" in cleaned_text or "m.s." in cleaned_text:
        degree = "a Master's degree"
    elif "phd" in cleaned_text or "doctor" in cleaned_text:
        degree = "a PhD research background"
        
    exp_summary = "an entry-level professional"
    if "Experienced" in exp_level:
        exp_summary = "a seasoned professional with extensive industry-aligned experience"
    elif "Intermediate" in exp_level:
        exp_summary = "a mid-level professional with functional industry background"
        
    summary = (
        f"This profile demonstrates the qualifications of {exp_summary} specializing in the {predicted_domain} domain. "
        f"The candidate holds {degree} and displays a core alignment with industry standards. "
        f"With solid structural formatting and a defined technical foundation, this candidate presents strong indicators for related professional tracks."
    )
    return summary

def generate_report_text(
    filename: str,
    primary_domain: str,
    scores_dict: dict[str, float],
    ats_score: int,
    strength_score: int,
    score_breakdown: dict[str, int],
    exp_level: str,
    present_tech_skills: list[str],
    missing_skills: list[str],
    soft_skills: list[str],
    strengths: list[str],
    weaknesses: list[str],
    action_verbs: list[str],
    contact_details: dict[str, str]
) -> str:
    """
    Generates a highly detailed, professional plain-text report for corporate downloads.
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    report = f"""================================================================================
                    AI RESUME PERFORMANCE & AUDIT REPORT                  
================================================================================
Generated on: {timestamp}
Assessed Primary Domain: {primary_domain}
Assessed Experience Level: {exp_level}

--------------------------------------------------------------------------------
1. PARSED CANDIDATE DETAILS
--------------------------------------------------------------------------------
* Email: {contact_details['email']}
* Phone: {contact_details['phone']}
* LinkedIn Profile: {contact_details['linkedin']}
* GitHub Profile: {contact_details['github']}

--------------------------------------------------------------------------------
2. GLOBAL COMPLIANCE METRICS
--------------------------------------------------------------------------------
* Global ATS Compatibility Score: {ats_score} / 100
* Resume Content Strength Score: {strength_score} / 100

Score Parameters Breakdown:
"""
    for param, score in score_breakdown.items():
        max_val = 40 if "Technical" in param else (30 if "Section" in param else 15)
        report += f"  - {param:<30} : {score:<2} / {max_val} pts\n"

    report += f"""
--------------------------------------------------------------------------------
3. MULTI-DOMAIN CLASSIFICATION SCORES (ML TF-IDF VECTOR MATCHING)
--------------------------------------------------------------------------------
Your text matching vector weights across the 8 corporate profiles:
"""
    for dom, val in scores_dict.items():
        marker = " [★ Primary Track]" if dom == primary_domain else ""
        report += f"  - {dom:<25} : {val}%{marker}\n"

    report += f"""
--------------------------------------------------------------------------------
4. PARSED SKILLS ANALYSIS
--------------------------------------------------------------------------------
* Technical Skills Registered ({len(present_tech_skills)} total unique terms found):
  {', '.join(present_tech_skills) if present_tech_skills else 'No standard technology keywords matched'}

* Soft Skills Registered ({len(soft_skills)} terms):
  {', '.join(soft_skills) if soft_skills else 'No standard interpersonal keywords matched'}

* Action Verbs Detected ({len(action_verbs)} terms):
  {', '.join(action_verbs) if action_verbs else 'No standard active verbs matched'}

--------------------------------------------------------------------------------
5. DYNAMIC SKILL GAP REMEDIATION ({primary_domain.upper()} FOCUS)
--------------------------------------------------------------------------------
These essential domain-specific keywords were absent. We advise learning and placing them:
{', '.join(missing_skills) if missing_skills else 'No gaps detected! Excellent keyword coverage.'}

--------------------------------------------------------------------------------
6. QUALITY INSIGHTS & DYNAMIC FEEDBACK
--------------------------------------------------------------------------------
[✓] Core Strengths:
"""
    for idx, strg in enumerate(strengths, 1):
        report += f"  {idx}. {strg}\n"

    report += "\n[!] Priority Areas for Improvement:\n"
    for idx, weak in enumerate(weaknesses, 1):
        report += f"  {idx}. {weak}\n"

    report += f"""
--------------------------------------------------------------------------------
7. DEDICATED CAREER ROADMAP & ROLES RECOMMENDATIONS
--------------------------------------------------------------------------------
Target Professional Track: {primary_domain}
Recommended Roles to Apply: {', '.join(CAREER_RECOMMENDATIONS[primary_domain]['jobs'])}

Learning Roadmap Steps:
"""
    roadmap = CAREER_RECOMMENDATIONS[primary_domain]["roadmap"]
    for idx, step in enumerate(roadmap, 1):
        report += f"  Step {idx}: {step}\n"
        
    report += "\nRecommended Study Materials:\n"
    resources = CAREER_RECOMMENDATIONS[primary_domain]["learning_resources"]
    for res in resources:
        report += f"  - {res}\n"

    report += """
================================================================================
                      End of AI Resume Analytics Report
================================================================================
"""
    return report
