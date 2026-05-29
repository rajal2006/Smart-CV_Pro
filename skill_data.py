# skill_data.py
# This file stores the structured skills database, resume tips, career recommendations, 
# and job roles for all 8 major domains: AI/ML, Data Science, Web Development, Cloud, 
# Cybersecurity, App Development, UI/UX, and DevOps.

SKILLS_DB = {
    "AI/ML": [
        "python", "machine learning", "deep learning", "neural networks", "scikit-learn",
        "tensorflow", "keras", "pytorch", "natural language processing", "nlp", "computer vision",
        "opencv", "reinforcement learning", "large language models", "llm", "transformers",
        "hugging face", "langchain", "prompt engineering", "supervised learning", "unsupervised learning",
        "model deployment", "mlops", "fastai", "xgboost", "lightgbm", "regression", "classification",
        "clustering", "dimensionality reduction", "vector databases", "pinecone", "milvus", "chromadb",
        "generative ai", "gan", "cnn", "rnn", "lstm", "bert", "gpt", "fine-tuning", "bert"
    ],
    "Data Science": [
        "python", "r language", "sql", "pandas", "numpy", "scipy", "data visualization",
        "tableau", "power bi", "excel", "exploratory data analysis", "eda", "statistics",
        "probability", "data cleaning", "data wrangling", "database management", "postgresql",
        "mysql", "sqlite", "nosql", "mongodb", "hadoop", "spark", "big data", "rstudio",
        "sas", "data pipelines", "elt", "etl", "dashboards", "data warehouse", "snowflake",
        "databricks", "matplotlib", "seaborn", "plotly", "a/b testing", "hypothesis testing"
    ],
    "Web Development": [
        "html", "css", "javascript", "typescript", "react", "angular", "vue", "next.js",
        "node.js", "express", "django", "flask", "fastapi", "bootstrap", "tailwind css",
        "jquery", "ajax", "wordpress", "php", "ruby on rails", "asp.net", "rest api",
        "graphql", "web sockets", "sass", "webpack", "npm", "yarn", "redux", "state management",
        "ui/ux", "responsive design", "figma", "git", "github", "seo", "web security", "prisma", "nextauth"
    ],
    "Cloud": [
        "aws", "amazon web services", "azure", "gcp", "google cloud platform", "cloud architecture",
        "serverless", "lambda", "ec2", "s3", "iam", "cloudformation", "virtualization",
        "linux", "bash scripting", "gitops", "monitoring", "prometheus", "grafana", "nginx",
        "load balancing", "auto scaling", "networking", "vpc", "subnet", "route53", "rds",
        "dynamodb", "blob storage", "cloud security", "hybrid cloud", "dns"
    ],
    "Cybersecurity": [
        "cybersecurity", "information security", "network security", "penetration testing",
        "ethical hacking", "vulnerability assessment", "firewalls", "siem", "cryptography",
        "incident response", "malware analysis", "wireshark", "metasploit", "nmap", "kali linux",
        "owasp", "comptia security+", "cissp", "ceh", "identity access management", "iam",
        "threat intelligence", "risk assessment", "compliance", "gdpr", "soc", "intrusion detection",
        "ids", "ips", "data encryption", "active directory", "zero trust", "soc2", "hipaa", "security auditing"
    ],
    "App Development": [
        "swift", "swiftui", "kotlin", "java", "flutter", "dart", "react native", "xcode",
        "android studio", "ios development", "android development", "mobile development", "cocoapods",
        "gradle", "testflight", "play store", "app store", "firebase", "sqlite", "mobile UI",
        "push notifications", "coredata", "room database", "objective-c", "phonegap", "ionic", "xamarin"
    ],
    "UI/UX": [
        "figma", "adobe xd", "sketch", "invision", "wireframing", "prototyping", "user research",
        "user journeys", "information architecture", "interaction design", "visual design", "ui design",
        "ux design", "usability testing", "personas", "heuristic evaluation", "mockups", "typography",
        "color theory", "design systems", "storyboarding", "site maps", "balsamiq", "product design"
    ],
    "DevOps": [
        "docker", "kubernetes", "k8s", "terraform", "ansible", "jenkins", "ci/cd", "github actions",
        "gitlab ci", "argocd", "helm", "devops", "chef", "puppet", "vagrant", "bash scripting",
        "shell scripting", "powershell", "linux administration", "sysadmin", "prometheus", "grafana",
        "elk stack", "logstash", "kibana", "splunk", "aws devops", "azure devops", "continuous integration"
    ]
}

# Soft Skills to detect in the resume
SOFT_SKILLS = [
    "communication", "teamwork", "collaboration", "leadership", "problem solving",
    "critical thinking", "time management", "adaptability", "creativity", "work ethic",
    "interpersonal skills", "public speaking", "active listening", "negotiation",
    "conflict resolution", "decision making", "project management", "organization",
    "emotional intelligence", "flexibility", "presentation", "mentoring", "critical analysis"
]

# Section Headers keywords for structure audit
SECTION_HEADERS = {
    "contact_info": ["contact", "email", "phone", "linkedin", "github", "address", "portfolio", "website"],
    "education": ["education", "academic", "university", "college", "degree", "schooling", "qualifications"],
    "experience": ["experience", "employment", "work history", "professional background", "internship", "job history", "work experience"],
    "projects": ["projects", "personal projects", "academic projects", "key projects", "work achievements", "featured projects"],
    "skills": ["skills", "technical skills", "technologies", "expertise", "competencies", "tools", "languages"],
    "certifications": ["certifications", "licenses", "courses", "certificates", "awards", "achievements", "credentials"]
}

# Common ATS Action Verbs to analyze style density
ACTION_VERBS = [
    "designed", "engineered", "developed", "implemented", "optimized", "spearheaded", "formulated",
    "pioneered", "led", "architected", "automated", "streamlined", "created", "constructed",
    "migrated", "deployed", "analyzed", "managed", "coordinated", "delivered", "mentored",
    "reduced", "increased", "maximized", "saved", "boosted", "facilitated", "improved"
]

# Career Advice, Roadmaps, Resources, and Recommended Job Roles
CAREER_RECOMMENDATIONS = {
    "AI/ML": {
        "description": "AI/ML Engineers build predictive algorithms, neural networks, and generative AI models to solve complex intelligence problems.",
        "jobs": ["Machine Learning Engineer", "NLP Research Scientist", "Computer Vision Engineer", "Generative AI Developer", "AI Infrastructure Engineer"],
        "roadmap": [
            "Solidify math foundations (Linear Algebra, Calculus, Statistics).",
            "Master classic ML models using Scikit-Learn and move to PyTorch/TensorFlow.",
            "Study Deep Learning, Computer Vision, and NLP architectures (Transformers, LLMs).",
            "Learn MLOps principles (Model Registry, Tracking, API deployment with Docker/FastAPI)."
        ],
        "learning_resources": [
            "DeepLearning.AI: Machine Learning Specialization (Andrew Ng)",
            "Fast.ai: Practical Deep Learning for Coders",
            "Hugging Face: NLP and Transformers Course",
            "Kaggle: Learn Python and Introductory Machine Learning"
        ]
    },
    "Data Science": {
        "description": "Data Scientists clean, analyze, and model large datasets to derive quantitative, actionable business insights.",
        "jobs": ["Data Scientist", "Data Analyst", "Quantitative Analyst", "Data Engineer", "Business Intelligence Specialist"],
        "roadmap": [
            "Master SQL aggregations and advanced Python libraries (Pandas, NumPy).",
            "Deepen your expertise in Exploratory Data Analysis (EDA) and experimental A/B testing.",
            "Learn data storytelling and visualization tools like Tableau or Power BI.",
            "Build projects focusing on machine learning forecasting and business value mapping."
        ],
        "learning_resources": [
            "Coursera: Google Data Analytics Professional Certificate",
            "Kaggle: Advanced SQL and Data Visualization Courses",
            "YouTube: StatQuest with Josh Starmer",
            "Book: 'Storytelling with Data' by Cole Nussbaumer Knaflic"
        ]
    },
    "Web Development": {
        "description": "Web Developers create interactive, user-facing, and server-side web applications using frontend and backend technologies.",
        "jobs": ["Full Stack Developer", "Frontend Engineer", "Backend Developer", "TypeScript Specialist", "Web Solutions Architect"],
        "roadmap": [
            "Master React.js or modern Meta-frameworks like Next.js.",
            "Learn server-side design: RESTful & GraphQL APIs, secure JWT sessions, and SQL databases.",
            "Understand modern CSS systems (Tailwind CSS) and responsive accessibility design.",
            "Deploy highly optimized applications on Vercel, Docker containers, or serverless functions."
        ],
        "learning_resources": [
            "freeCodeCamp: Responsive Web Design & JavaScript Algorithms",
            "The Odin Project: Full Stack JavaScript Curriculum",
            "YouTube: JavaScript Mastery (Modern Full-stack builds)",
            "MDN Web Docs: CSS, DOM, and JavaScript references"
        ]
    },
    "Cloud": {
        "description": "Cloud Engineers architect secure, high-availability, and distributed cloud computing systems for companies.",
        "jobs": ["Cloud Architect", "Cloud Security Engineer", "AWS/Azure Solutions Developer", "Systems Administrator"],
        "roadmap": [
            "Master core cloud concepts on AWS, Azure, or Google Cloud (Compute, Networking, IAM, Storage).",
            "Learn Linux administration and bash/shell automation scripting.",
            "Obtain foundational certifications like AWS Solutions Architect or Azure Administrator.",
            "Build and secure scalable, auto-scaling infrastructure deployments."
        ],
        "learning_resources": [
            "AWS Skill Builder & Microsoft Learn Platforms",
            "YouTube: TechWorld with Nana (Cloud & Container tracks)",
            "Coursera: Google Cloud Engineering Specialization",
            "A Cloud Guru: Cloud Training Libraries"
        ]
    },
    "Cybersecurity": {
        "description": "Cybersecurity professionals secure digital infrastructures, investigate threat incidents, and execute defensive/offensive testing.",
        "jobs": ["Cybersecurity Analyst", "Penetration Tester (Ethical Hacker)", "SOC Analyst", "Information Security Officer", "Vulnerability Engineer"],
        "roadmap": [
            "Deepen your understanding of computer networking, VPNs, firewalls, and active directories.",
            "Learn defensive tools (Wireshark, SIEM systems) and offensive suites (Metasploit, Nmap, Kali Linux).",
            "Understand compliance frameworks (OWASP Top 10, GDPR, HIPAA, SOC2).",
            "Prepare for core certificates like CompTIA Security+, CEH, or eJPT."
        ],
        "learning_resources": [
            "TryHackMe: Practical Cyber Security Training Labs",
            "Hack The Box: Offensive Penetration Testing Environments",
            "YouTube: Professor Messer (Security+ Study Course)",
            "Google: Professional Cybersecurity Certificate on Coursera"
        ]
    },
    "App Development": {
        "description": "App Developers build mobile, tablet, and wearable device software for iOS and Android environments.",
        "jobs": ["iOS Engineer", "Android Developer", "Flutter Developer", "Mobile App Architect", "React Native Developer"],
        "roadmap": [
            "Master Swift/SwiftUI for native iOS development, or Kotlin/Java for native Android.",
            "Learn Flutter/Dart or React Native for multi-platform application strategies.",
            "Understand mobile state management, local database sync (SQLite, CoreData), and background tasks.",
            "Learn mobile CI/CD, push notifications, and App/Play Store deployment pipelines."
        ],
        "learning_resources": [
            "Hacking with Swift: 100 Days of SwiftUI (Paul Hudson)",
            "Android Developers: Kotlin Bootcamp & Android Basics Course",
            "Flutter Dev Docs: Complete Getting Started Tutorials",
            "Udemy: Flutter & React Native Bootcamps by Maximilian Schwarzmüller"
        ]
    },
    "UI/UX": {
        "description": "UI/UX Designers structure beautiful interface screens, interactive prototypes, and intuitive digital product flows.",
        "jobs": ["UI/UX Designer", "Product Designer", "User Researcher", "Interaction Designer", "Information Architect"],
        "roadmap": [
            "Master industry-standard prototyping tools (Figma, Adobe XD).",
            "Learn user research methods, persona mapping, and usability testing procedures.",
            "Understand accessibility protocols (WCAG), layout grids, typography, and design systems.",
            "Build a high-fidelity visual portfolio showcasing end-to-end case studies and user tests."
        ],
        "learning_resources": [
            "Coursera: Google UX Design Professional Certificate",
            "YouTube: Flux Academy / AJ&Smart UI guides",
            "Figma: Learn Design Interactive Exercises",
            "Book: 'Don't Make Me Think' by Steve Krug"
        ]
    },
    "DevOps": {
        "description": "DevOps Engineers manage automated software deployment pipelines, continuous integration, infrastructure, and server health monitoring.",
        "jobs": ["DevOps Engineer", "Site Reliability Engineer (SRE)", "Platform Engineer", "CI/CD Pipeline Specialist", "Build Engineer"],
        "roadmap": [
            "Master containerization technologies (Docker) and orchestration (Kubernetes).",
            "Learn Infrastructure as Code (IaC) principles using Terraform.",
            "Construct robust CI/CD pipelines with GitHub Actions, GitLab CI, or Jenkins.",
            "Implement enterprise monitoring dashboards using Prometheus, Grafana, and ELK Stack."
        ],
        "learning_resources": [
            "KodeKloud: DevOps Training and Lab Environments",
            "YouTube: Nana (TechWorld with Nana) for Kubernetes & CI/CD",
            "Book: 'The Phoenix Project' by Gene Kim",
            "Linux Foundation: Kubernetes Certified Administrator (CKA)"
        ]
    }
}

RESUME_TIPS = [
    {
        "title": "Start with Strong Action Verbs",
        "description": "Begin every bullet point in your Experience section with high-impact action verbs (e.g. 'Engineered', 'Streamlined', 'Optimized') instead of descriptive text like 'Responsible for' or 'Helped with'."
    },
    {
        "title": "Quantify Achievements Always",
        "description": "Show results using numbers. Write: 'Optimized PostgreSQL database queries, reducing average API response times by 35%' rather than 'Helped speed up backend databases'."
    },
    {
        "title": "Clean Single-Column Formatting",
        "description": "Keep layout templates clean. Avoid complex double-column styles, headers/footers, background tables, or logos. ATS parsers read left-to-right, top-to-bottom and struggle with multiple columns."
    },
    {
        "title": "Avoid Graphic and Image Profiles",
        "description": "Do not place pictures, progress bars representing skill percentages, or charts in your resume. ATS tools cannot read pixels and convert them to text, often resulting in empty files or parsing errors."
    },
    {
        "title": "Integrate Core Job Keywords",
        "description": "Analyze target descriptions and naturally integrate their exact technical keywords. Our skill matching system helps identify these gaps so you can place them naturally in your CV."
    }
]
