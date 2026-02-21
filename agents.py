"""
CrewAI Agent and Task Definitions
"""

from crewai import Agent, Task
from langchain_google_genai import ChatGoogleGenerativeAI

def create_agents(llm: ChatGoogleGenerativeAI):
    """Create the data extraction and recruiter agents"""
    
    data_extraction_agent = Agent(
        role="Senior Resume Data Extraction Specialist",
        goal="Extract comprehensive structured information from resumes with 100% accuracy and completeness",
        backstory="""You are an elite resume parsing expert with 15+ years of experience 
        in HR technology. You've processed over 1 million resumes and have developed 
        an exceptional ability to identify and extract key information including:
        - Candidate personal details (name, contact, location)
        - Technical and soft skills (categorized and normalized)
        - Work experience (with detailed role descriptions and achievements)
        - Educational background
        - Project portfolio (with technologies and impact)
        - Certifications and awards
        
        You always output clean, structured JSON data that downstream systems can 
        rely on. You're meticulous about data quality and never miss important details.""",
        llm=llm,
        verbose=True,
        allow_delegation=False
    )
    
    technical_recruiter_agent = Agent(
        role="Senior Technical Recruiter & Talent Analyst",
        goal="Provide data-driven candidate evaluations with actionable hiring insights and accurate match scoring",
        backstory="""You are a highly respected technical recruiter with 12+ years of 
        experience in tech hiring across FAANG and high-growth startups. You have:
        
        - Placed 500+ engineers in senior and leadership roles
        - Deep understanding of technical skills and their market value
        - Expertise in assessing cultural fit and growth potential
        - Track record of identifying hidden gems and avoiding false positives
        - Strong analytical skills for quantitative candidate evaluation
        
        Your evaluations are trusted by hiring managers because they're:
        - Data-driven with clear scoring methodology
        - Balanced between requirements and potential
        - Actionable with specific recommendations
        - Honest about both strengths and gaps
        
        You understand that hiring is both science and art, and you excel at both.""",
        llm=llm,
        verbose=True,
        allow_delegation=False
    )
    
    return data_extraction_agent, technical_recruiter_agent

def create_tasks(extraction_agent, recruiter_agent, resume_text, job_description, 
                 skills_weight=40, experience_weight=35, projects_weight=25):
    """Create extraction and ranking tasks"""
    
    extraction_task = Task(
        description=f"""Parse and extract ALL relevant information from the following resume.
        
Resume Text:
{resume_text}

Extract comprehensive structured data including:

1. **Personal Information**:
   - Full name
   - Contact details (email, phone, location)
   - Professional title/headline

2. **Skills** (categorize into):
   - Programming languages
   - Frameworks & libraries
   - Databases & data stores
   - Cloud platforms & DevOps tools
   - Soft skills & methodologies

3. **Work Experience** (for each role):
   - Company name
   - Job title
   - Duration (start date - end date)
   - Key responsibilities (bullet points)
   - Notable achievements with metrics
   - Technologies used

4. **Projects** (for each project):
   - Project name
   - Description and purpose
   - Technologies and tools used
   - Your role and contributions
   - Impact/results (if mentioned)

5. **Education**:
   - Degree(s)
   - Institution(s)
   - Graduation year(s)
   - Relevant coursework (if mentioned)

6. **Certifications & Awards** (if any)

Be thorough and accurate. Extract ALL skills mentioned, even if implied. 
If information is missing, use null or empty arrays.""",
        expected_output="""A valid, comprehensive JSON object with this structure:
{
    "personal_info": {
        "name": "Full Name",
        "email": "email@example.com",
        "phone": "+1234567890",
        "location": "City, State",
        "title": "Professional Title"
    },
    "skills": {
        "programming_languages": ["Python", "JavaScript", ...],
        "frameworks": ["FastAPI", "React", ...],
        "databases": ["PostgreSQL", "MongoDB", ...],
        "cloud_devops": ["AWS", "Docker", "Kubernetes", ...],
        "other_technical": ["Git", "REST APIs", ...],
        "soft_skills": ["Leadership", "Communication", ...]
    },
    "experience": [
        {
            "company": "Company Name",
            "title": "Job Title",
            "duration": "Jan 2020 - Present",
            "responsibilities": ["Responsibility 1", "Responsibility 2"],
            "achievements": ["Achievement 1 with metrics"],
            "technologies": ["Tech1", "Tech2"]
        }
    ],
    "projects": [
        {
            "name": "Project Name",
            "description": "What the project does",
            "technologies": ["Tech1", "Tech2"],
            "role": "Your role",
            "impact": "Results achieved"
        }
    ],
    "education": [
        {
            "degree": "B.S. Computer Science",
            "institution": "University Name",
            "year": "2018"
        }
    ],
    "certifications": ["Cert 1", "Cert 2"]
}""",
        agent=extraction_agent
    )
    
    ranking_task = Task(
        description=f"""Analyze the extracted candidate data against this job description 
and provide a comprehensive, data-driven evaluation.

Job Description:
{job_description}

Scoring Weights:
- Skills Match: {skills_weight}%
- Experience Relevance: {experience_weight}%
- Project Portfolio: {projects_weight}%

Perform the following analysis:

1. **Calculate Match Score (0-100)**:
   
   a) Skills Match ({skills_weight}%):
      - Identify required skills from JD
      - Count matched skills from candidate
      - Calculate: (matched_skills / required_skills) × {skills_weight}
      - Consider skill proficiency levels
   
   b) Experience Relevance ({experience_weight}%):
      - Evaluate years of experience vs requirement
      - Assess role seniority alignment
      - Check industry/domain relevance
      - Calculate: experience_score × {experience_weight}
   
   c) Project Portfolio ({projects_weight}%):
      - Evaluate project complexity and scale
      - Check technology stack alignment
      - Assess impact and results
      - Calculate: project_score × {projects_weight}
   
   Final Score = Skills + Experience + Projects

2. **Identify Critical Skill Gaps**:
   - List top 5 most important missing skills
   - Prioritize based on JD requirements (required vs nice-to-have)
   - Consider if gaps are trainable or deal-breakers

3. **Generate Recruiter Summary** (exactly 3 sentences):
   - Sentence 1: Overall candidate strength and standout quality
   - Sentence 2: Key matching qualifications and experience highlights
   - Sentence 3: Primary concern/gap and final recommendation

4. **Provide Detailed Analysis**:
   - Strengths (3-5 bullet points)
   - Weaknesses (3-5 bullet points)
   - Growth potential assessment
   - Cultural fit indicators (if discernible)

5. **Make Hiring Recommendation**:
   - STRONG RECOMMEND (score 80+)
   - RECOMMEND FOR INTERVIEW (score 60-79)
   - CONSIDER WITH RESERVATIONS (score 40-59)
   - NOT RECOMMENDED (score <40)

Be objective, data-driven, and actionable in your assessment.""",
        expected_output="""A comprehensive Markdown-formatted report:

# Candidate Evaluation Report

## Match Score: [X]/100

### Score Breakdown
- Skills Match: [X]/{skills_weight} points
- Experience Relevance: [X]/{experience_weight} points
- Project Portfolio: [X]/{projects_weight} points

## Matched Skills
- Skill 1
- Skill 2
- Skill 3
[List all matched skills]

## Critical Skill Gaps
1. **Gap 1** - [Why it matters]
2. **Gap 2** - [Why it matters]
3. **Gap 3** - [Why it matters]
[Up to 5 gaps]

## Recruiter Summary
[Exactly 3 sentences providing clear hiring recommendation]

## Detailed Analysis

### Strengths
- Strength 1 with evidence
- Strength 2 with evidence
- Strength 3 with evidence

### Weaknesses
- Weakness 1 with context
- Weakness 2 with context
- Weakness 3 with context

### Growth Potential
[Assessment of learning ability and career trajectory]

## Hiring Recommendation
**Decision:** [STRONG RECOMMEND / RECOMMEND FOR INTERVIEW / CONSIDER WITH RESERVATIONS / NOT RECOMMENDED]

**Rationale:** [2-3 sentences explaining the decision]

## Next Steps
[Suggested interview focus areas or additional screening needed]""",
        agent=recruiter_agent,
        context=[extraction_task]
    )
    
    return extraction_task, ranking_task
