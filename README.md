# AI Resume Analyzer 🚀

A highly professional, lightweight, and local AI-powered Resume Analyzer web application built using Python, Streamlit, and scikit-learn. It processes raw resumes (PDFs/TXTs) to extract technical and soft skills, evaluate ATS compatibility scores, identify critical skill gaps, and suggest tailored learning paths—all 100% locally and completely free.

Designed with a stunning student portfolio aesthetic, this project is fully optimized for a visual showcase on GitHub, personal portfolios, and professional social networks like LinkedIn.

---

## 📂 Project Folder Structure

The project has been architected according to clean coding standards, separating our data, business logic, and UI components into independent, reusable modules.

```directory
Ai resume_analyzer/
├── requirements.txt      # Core project package dependencies
├── app.py                # Main Streamlit web application & UI layouts
├── skill_data.py         # Static skills database, tips, and roadmaps
├── helper.py             # Text parsing, scoring, and ML similarity calculations
├── sample_resume.txt     # Mixed tech stack resume for instant testing
└── README.md             # Project documentation and interview prep guide
```

### File Explanations:
1. **`requirements.txt`**: Manages exact library versions to ensure immediate out-of-the-box local operation.
2. **`app.py`**: Controls the Streamlit application structure, sidebar routing, custom page styling (custom HTML/CSS templates), interactive Matplotlib visualizations, and report exports.
3. **`skill_data.py`**: Decouples the structured keyword mapping, career recommendation databases, and ATS writing guidelines from the application logic. Easy to edit or expand.
4. **`helper.py`**: The computational brain. Handles PDF text extraction via `pdfplumber`, text cleaning/regex scanning, and executes a vector-based cosine similarity model for career profiling.
5. **`sample_resume.txt`**: A pre-formulated sample resume with mixed skills (React, AWS, Python, scikit-learn) so recruiters or users can test the application with a single click.

---

## 🚀 Key Features

*   **⚡ PDF & TXT Parsing**: Instant extraction of raw unstructured text using `pdfplumber`.
*   **🤖 Local ML Classification**: Uses a scikit-learn TF-IDF Vectorizer and Cosine Similarity to classify resumes into 5 key categories (Data Science, Web Development, AI/ML, Cloud Computing, Cybersecurity).
*   **📊 Dynamic ATS Scoring (out of 100)**: Evaluates technical skills matching (40%), professional sections (30%), soft skills (15%), and formatting/length (15%).
*   **🛠️ Interactive Skills Checklist**: Groups parsed skills visually and lists priority skill gaps with colorful tags.
*   **⚖️ Strengths & Weaknesses Feedback**: Offers immediate, actionable, and dynamic text critiques on format, length, and technical depth.
*   **🎓 Step-by-Step Learning Roadmaps**: Generates domain-specific roadmaps and connects users to top free resources.
*   **📥 PDF-Friendly Analysis Report**: Renders and downloads a complete plain-text performance report with one click.
*   **💻 Responsive Custom CSS UI**: Beautifully optimized for light & dark operating system views.

---

## 🛠️ Step-by-Step Local Setup & Execution

Follow these simple commands to run the application locally on your computer.

### Prerequisites
Make sure you have **Python 3.8 to 3.11** installed on your system. You can check your version by running:
```bash
python3 --version
```

### Installation Steps

1.  **Clone or Open the Project Directory**
    Open your command line interface (Terminal on macOS/Linux or Command Prompt/PowerShell on Windows) and navigate inside the project directory:
    ```bash
    cd "/Users/rajalgadhvi/Ai resume_analyzer"
    ```

2.  **Create a Virtual Environment (Highly Recommended)**
    Create a clean sandboxed Python environment to avoid package conflicts:
    ```bash
    python3 -m venv venv
    ```

3.  **Activate the Virtual Environment**
    *   **macOS / Linux**:
        ```bash
        source venv/bin/activate
        ```
    *   **Windows (Command Prompt)**:
        ```cmd
        venv\Scripts\activate.bat
        ```
    *   **Windows (PowerShell)**:
        ```powershell
        .\venv\Scripts\Activate.ps1
        ```

4.  **Install Required Dependencies**
    Upgrade pip and install the lightweight requirements package:
    ```bash
    pip install --upgrade pip
    ```
    ```bash
    pip install -r requirements.txt
    ```

5.  **Run the Streamlit Application**
    Launch the Streamlit local development server:
    ```bash
    streamlit run app.py
    ```

6.  **Access the Application**
    After running the command, Streamlit will automatically open your default browser. If it doesn't, navigate to the local host address in your browser search bar:
    ```
    http://localhost:8501
    ```

---

## 🧠 Machine Learning & Scoring Logic

Hiring managers love to hear *how* code works. Here is a technical breakdown of the analyzer logic:

### 1. Domain Classification Model (TF-IDF + Cosine Similarity)
Instead of relying on heavy pre-trained models or expensive APIs, we implemented a highly elegant and educational mathematical approach:
*   We create "Domain Profile Documents" by combining all pre-defined technical keywords for our 5 categories (Data Science, Web Development, AI/ML, Cloud Computing, Cybersecurity).
*   The raw resume text is preprocessed: lowercase conversion, non-alphanumeric removal, and standard English stop words filtering.
*   We load scikit-learn's `TfidfVectorizer` to convert all the documents (domain profiles + cleaned resume text) into numerical **TF-IDF vectors** (Term Frequency-Inverse Document Frequency).
*   We compute the **Cosine Similarity** between the resume vector and each of the 5 category vectors.
*   The category returning the highest similarity score represents the **Primary Match**, while others show secondary strengths.

### 2. Resume Scoring Breakdown (Max 100)
Our scoring algorithm is inspired by real-world ATS scanners:
*   **Technical Skills (Max 40 pts)**: Awarded based on technical skill count in the primary matched domain and general tech footprint.
*   **Resume Structure (Max 30 pts)**: Detects whether 6 standard sections exist (Contact, Skills, Experience, Education, Projects, Certifications) to ensure standard parsing.
*   **Soft Skills (Max 15 pts)**: Scans for key interpersonal verbs, rewarding 3 points per skill (capped at 15).
*   **Word Count & Density (Max 15 pts)**: Evaluates structural verbosity. Optimal resumes have 250 to 800 words (full points). Very short or excessively verbose resumes receive scaled penalties.

---

## 🎓 Interview Prep Guide (Project Explanation)

Here is how you can explain this project during a software engineering or data science interview to wow your interviewer:

### Q1. Why did you choose this architecture and tech stack?
> *"I chose Streamlit, Python, and scikit-learn because I wanted to build a high-performance, client-side application that is 100% free, runs offline, and doesn't rely on third-party APIs (like OpenAI) which incur hosting costs and present data privacy risks. By decoupling the static databases (`skill_data.py`), analysis processing (`helper.py`), and the user interface (`app.py`), the codebase remains highly modular, robust, and easy to maintain."*

### Q2. How does the classification system work without a pre-trained deep learning model?
> *"To keep the project lightweight and fast, I designed a custom vector space retrieval model. It uses scikit-learn's `TfidfVectorizer` to represent both the resume and our core domain databases in a high-dimensional vector space. I then calculated the Cosine Similarity between the resume and each domain vector. This gives us mathematically sound, explainable matching percentages for each category. If the resume has zero overlap with any category, it falls back to a rule-based matching system."*

### Q3. How do you handle errors like PDF scanning issues or corrupted uploads?
> *"I used `pdfplumber` for PDF text extraction because it is highly robust with layout alignments. The extraction functions are wrapped in standard `try-except` blocks. If a PDF is scrambled or contains only images, the program handles it gracefully by returning empty strings and displaying a clean error message in the UI instead of breaking the server. I also integrated an instant testing button that reads a pre-saved text file directly from disk, facilitating immediate proof-of-concept testing."*

---

## 💼 LinkedIn Project Showcase Copy

Copy and paste this high-impact post on LinkedIn to share your project with your network and attract hiring managers!

***

🚀 **I just built and launched a completely local, AI-powered Resume Analyzer using Python, Streamlit, and Machine Learning!** 💼

Finding a job in tech is highly competitive, and over 75% of resumes are filtered out by Applicant Tracking Systems (ATS) before ever reaching a human recruiter. 

To help job-seekers audit and optimize their CVs, I built a lightweight web application that does exactly this, without relying on paid APIs or external hosting services.

### 🌟 Key Highlights:
*   **📄 Intelligent Parsing**: Upload a PDF or TXT resume and parse unstructured text instantly.
*   **🤖 Local ML Classification**: Uses scikit-learn's TF-IDF Vectorizer and Cosine Similarity to classify resumes into Data Science, Web Development, AI/ML, Cloud Computing, or Cybersecurity.
*   **📊 ATS Score Breakdown**: Computes an objective score out of 100 based on technical skill count, soft skills, word counts, and structural sections.
*   **⚠️ Gap Analysis**: Instantly highlights exactly which core technical skills are missing for your target career path.
*   **🎓 Career Roadmaps**: Generates custom step-by-step learning plans and links you to high-quality free learning resources.
*   **📥 Portable Reports**: Renders and downloads a complete performance text report with a single click.

I focused heavily on visual quality, implementing responsive CSS, interactive Matplotlib charts, visual progress indicators, and an "Instant Test Drive" button so users can see it work in real time with one click.

Learning how to vectorize text using Cosine Similarity was an amazing experience, and it shows how powerful classic Machine Learning is for real-world NLP problems!

👉 **Check out the code on my GitHub!** [Insert your GitHub URL]

#MachineLearning #Python #Streamlit #DataScience #WebDevelopment #NLP #SoftwareEngineering #PortfolioProject #ATS

***
