"""
Sample Resume and Job Description Data
Use these for testing the system
"""

SAMPLE_RESUME_1 = """
SARAH CHEN
Senior Software Engineer
Email: sarah.chen@email.com | Phone: (555) 123-4567
LinkedIn: linkedin.com/in/sarahchen | GitHub: github.com/sarahchen
Location: San Francisco, CA

PROFESSIONAL SUMMARY
Results-driven Senior Software Engineer with 7+ years of experience building scalable 
backend systems and AI-powered applications. Expert in Python, FastAPI, and cloud 
infrastructure. Passionate about leveraging LLMs to solve real-world problems.

TECHNICAL SKILLS
Languages: Python, JavaScript, TypeScript, SQL, Go
Frameworks: FastAPI, Django, Flask, React, Node.js
Databases: PostgreSQL, MongoDB, Redis, Elasticsearch
Cloud & DevOps: AWS (EC2, S3, Lambda, RDS), Docker, Kubernetes, Terraform
AI/ML: OpenAI API, LangChain, Hugging Face, TensorFlow, PyTorch
Tools: Git, GitHub Actions, Jenkins, Datadog, Grafana

PROFESSIONAL EXPERIENCE

Senior Backend Engineer | TechCorp AI | San Francisco, CA | Jan 2021 - Present
• Architected and deployed microservices handling 5M+ API requests daily using FastAPI
• Integrated GPT-4 and Claude APIs for intelligent document processing, improving accuracy by 45%
• Optimized PostgreSQL queries and implemented Redis caching, reducing latency by 60%
• Led migration to Kubernetes, achieving 99.9% uptime and 40% cost reduction
• Mentored 3 junior engineers and conducted code reviews for team of 12

Backend Engineer | StartupXYZ | San Francisco, CA | Jun 2018 - Dec 2020
• Built RESTful APIs using Django serving 500K+ daily active users
• Designed and implemented real-time analytics pipeline with Kafka and Elasticsearch
• Developed CI/CD pipelines using GitHub Actions, reducing deployment time by 70%
• Collaborated with ML team to deploy recommendation models in production
• Improved API response time by 50% through database optimization and caching

Software Engineer | DataSolutions Inc. | San Jose, CA | Jul 2016 - May 2018
• Developed data processing pipelines handling 10TB+ daily using Python and Spark
• Created automated testing framework, increasing code coverage from 40% to 85%
• Built internal tools for data visualization and monitoring using React and D3.js
• Participated in on-call rotation and resolved production incidents

PROJECTS

AI Resume Analyzer (2023)
• Built intelligent resume screening system using CrewAI and GPT-4
• Technologies: Python, FastAPI, LangChain, PostgreSQL, React
• Processed 50K+ resumes with 92% accuracy, saving 200+ hours of manual review
• Open-sourced on GitHub with 500+ stars

Real-time Chat Application (2022)
• Developed scalable WebSocket-based chat platform supporting 100K concurrent users
• Technologies: Python, FastAPI, Redis, PostgreSQL, React, Docker
• Implemented end-to-end encryption and message persistence
• Deployed on AWS ECS with auto-scaling

E-commerce Analytics Dashboard (2020)
• Created comprehensive analytics platform for online retailers
• Technologies: Python, Django, PostgreSQL, Redis, Celery, React
• Processed 1M+ transactions daily with real-time insights
• Reduced query time by 80% through data aggregation and caching

EDUCATION
Bachelor of Science in Computer Science | Stanford University | 2016
GPA: 3.8/4.0 | Dean's List (4 semesters)
Relevant Coursework: Algorithms, Databases, Machine Learning, Distributed Systems

CERTIFICATIONS
• AWS Certified Solutions Architect - Associate (2022)
• Kubernetes Administrator (CKA) (2021)
• MongoDB Certified Developer (2020)

ACHIEVEMENTS
• Won "Best Innovation" award at TechCorp AI Hackathon 2023
• Speaker at PyCon 2022: "Building Production-Ready LLM Applications"
• Contributed to open-source projects: FastAPI, LangChain, Streamlit
"""

SAMPLE_RESUME_2 = """
MICHAEL RODRIGUEZ
Full Stack Developer

Contact: michael.r@email.com | (555) 987-6543 | Austin, TX

SUMMARY
Passionate full-stack developer with 3 years of experience building web applications.
Strong foundation in JavaScript, React, and Node.js. Quick learner eager to work with AI technologies.

SKILLS
Frontend: React, Vue.js, HTML, CSS, JavaScript, TypeScript
Backend: Node.js, Express, Python (basic)
Databases: MySQL, MongoDB
Tools: Git, VS Code, Postman, npm

EXPERIENCE

Full Stack Developer | WebDev Agency | Austin, TX | 2021 - Present
• Developed responsive web applications using React and Node.js
• Built RESTful APIs with Express.js
• Worked with MySQL databases
• Collaborated with designers and product managers

Junior Developer | Local Startup | Austin, TX | 2020 - 2021
• Created landing pages and marketing websites
• Fixed bugs and added features to existing applications
• Learned agile development practices

PROJECTS

Personal Portfolio Website
• Built using React and deployed on Netlify
• Showcases my projects and skills

Todo App
• Simple task management application
• Technologies: React, Node.js, MongoDB

EDUCATION
Bachelor of Arts in Computer Science | University of Texas | 2020
"""

SAMPLE_JOB_DESCRIPTION_1 = """
Senior Backend Engineer - AI Platform

Company: InnovateTech AI
Location: San Francisco, CA (Hybrid)
Salary: $160,000 - $220,000 + equity

ABOUT THE ROLE
We're seeking an experienced Senior Backend Engineer to join our AI Platform team. 
You'll be building the infrastructure that powers our next-generation AI products, 
working with cutting-edge LLM technologies and serving millions of users.

REQUIRED QUALIFICATIONS
• 5+ years of professional software engineering experience
• Expert-level Python programming skills
• Strong experience with FastAPI or Django for building production APIs
• Proficiency in PostgreSQL and database optimization
• Experience with Redis or similar caching solutions
• Hands-on experience with Docker and Kubernetes
• Proven track record of integrating LLM APIs (OpenAI, Anthropic, etc.)
• Deep understanding of RESTful API design and microservices architecture
• Experience with AWS or GCP cloud platforms
• Strong system design and architecture skills

NICE TO HAVE
• Experience with CrewAI, LangChain, or similar AI frameworks
• Knowledge of vector databases (Pinecone, Weaviate, Chroma)
• Experience with streaming APIs and WebSockets
• Familiarity with Terraform or other IaC tools
• Background in machine learning or data science
• Open-source contributions
• Experience mentoring junior engineers

RESPONSIBILITIES
• Design and implement scalable backend services for AI applications
• Integrate and optimize LLM capabilities in production systems
• Build robust APIs serving millions of requests per day
• Optimize database queries and implement effective caching strategies
• Collaborate with ML engineers on model deployment and inference
• Participate in architecture decisions and technical planning
• Mentor junior team members and conduct code reviews
• Ensure system reliability, security, and performance

TECHNICAL STACK
• Languages: Python, Go
• Frameworks: FastAPI, gRPC
• Databases: PostgreSQL, Redis, Elasticsearch
• AI/ML: OpenAI API, LangChain, Hugging Face
• Infrastructure: AWS, Kubernetes, Docker, Terraform
• Monitoring: Datadog, Grafana, Sentry

WHAT WE OFFER
• Competitive salary and equity package
• Comprehensive health, dental, and vision insurance
• 401(k) with company match
• Flexible PTO and remote work options
• Learning and development budget ($2,000/year)
• Latest MacBook Pro and equipment
• Collaborative and innovative team culture
• Opportunity to work on cutting-edge AI technology

INTERVIEW PROCESS
1. Initial phone screen (30 min)
2. Technical assessment (take-home or live coding)
3. System design interview (60 min)
4. Team fit interview (45 min)
5. Final round with leadership (30 min)

We're an equal opportunity employer committed to building a diverse and inclusive team.
"""

SAMPLE_JOB_DESCRIPTION_2 = """
Junior Python Developer

Company: Small Tech Startup
Location: Remote
Salary: $60,000 - $80,000

ABOUT US
We're a small startup building web applications. Looking for someone eager to learn.

REQUIREMENTS
• 1-2 years of Python experience
• Basic knowledge of web frameworks (Django or Flask)
• Understanding of databases (PostgreSQL preferred)
• Git version control
• Good communication skills

NICE TO HAVE
• React or frontend experience
• AWS knowledge
• Docker basics

RESPONSIBILITIES
• Write Python code for backend features
• Fix bugs and maintain existing code
• Work with the team on new features
• Learn and grow your skills

BENEFITS
• Remote work
• Health insurance
• Flexible hours
"""

# Dictionary for easy access
SAMPLE_DATA = {
    "senior_engineer": {
        "resume": SAMPLE_RESUME_1,
        "job_description": SAMPLE_JOB_DESCRIPTION_1,
        "expected_score_range": (80, 95),
        "expected_recommendation": "STRONG RECOMMEND"
    },
    "junior_mismatch": {
        "resume": SAMPLE_RESUME_2,
        "job_description": SAMPLE_JOB_DESCRIPTION_1,
        "expected_score_range": (30, 50),
        "expected_recommendation": "NOT RECOMMENDED"
    },
    "junior_match": {
        "resume": SAMPLE_RESUME_2,
        "job_description": SAMPLE_JOB_DESCRIPTION_2,
        "expected_score_range": (65, 80),
        "expected_recommendation": "RECOMMEND FOR INTERVIEW"
    }
}

def get_sample(scenario: str = "senior_engineer"):
    """
    Get sample data for testing
    
    Args:
        scenario: One of 'senior_engineer', 'junior_mismatch', 'junior_match'
    
    Returns:
        Dictionary with resume, job_description, and expected results
    """
    return SAMPLE_DATA.get(scenario, SAMPLE_DATA["senior_engineer"])
