"""
AI-Powered Resume Screening & Ranking System
Built with CrewAI, Streamlit, and Google Gemini
"""

import os
import json
import io
from datetime import datetime
from typing import Dict, List, Optional
import streamlit as st
from dotenv import load_dotenv
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

from crewai import Agent, Task, Crew, Process
from langchain_google_genai import ChatGoogleGenerativeAI

# Import resume parsers
from resume_parser import ResumeParser
from agents import create_agents, create_tasks

# Load environment variables
load_dotenv()

# ============================================================================
# PAGE CONFIGURATION
# ============================================================================

st.set_page_config(
    page_title="AI Resume Screening System",
    page_icon="📋",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================================
# CUSTOM CSS STYLING
# ============================================================================

def load_custom_css():
    st.markdown("""
    <style>
    /* Main theme colors */
    :root {
        --primary-color: #6366f1;
        --secondary-color: #8b5cf6;
        --success-color: #10b981;
        --warning-color: #f59e0b;
        --danger-color: #ef4444;
    }
    
    /* Header styling */
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    .main-header h1 {
        font-size: 2.5rem;
        font-weight: 700;
        margin: 0;
    }
    
    .main-header p {
        font-size: 1.1rem;
        opacity: 0.9;
        margin-top: 0.5rem;
    }
    
    /* Card styling */
    .metric-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
        border-left: 4px solid var(--primary-color);
        margin-bottom: 1rem;
    }
    
    .score-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 2rem;
        border-radius: 15px;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    .score-value {
        font-size: 4rem;
        font-weight: 700;
        margin: 1rem 0;
    }
    
    /* Button styling */
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 0.75rem 2rem;
        border-radius: 8px;
        font-weight: 600;
        transition: all 0.3s;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
    }
    
    /* File uploader styling */
    .uploadedFile {
        border: 2px dashed var(--primary-color);
        border-radius: 10px;
        padding: 1rem;
    }
    
    /* Success/Warning/Error boxes */
    .success-box {
        background-color: #d1fae5;
        border-left: 4px solid var(--success-color);
        padding: 1rem;
        border-radius: 5px;
        margin: 1rem 0;
    }
    
    .warning-box {
        background-color: #fef3c7;
        border-left: 4px solid var(--warning-color);
        padding: 1rem;
        border-radius: 5px;
        margin: 1rem 0;
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background-color: #f8fafc;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    </style>
    """, unsafe_allow_html=True)

# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def initialize_llm():
    """Initialize the LLM with environment variables"""
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        st.error("⚠️ GOOGLE_API_KEY not found in environment variables!")
        st.stop()
    
    return ChatGoogleGenerativeAI(
        model=os.getenv("MODEL_NAME", "gemini-1.5-flash"),
        temperature=float(os.getenv("MODEL_TEMPERATURE", "0.3")),
        google_api_key=api_key
    )

def create_score_gauge(score: float):
    """Create a gauge chart for match score"""
    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=score,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': "Match Score", 'font': {'size': 24}},
        delta={'reference': 70, 'increasing': {'color': "green"}},
        gauge={
            'axis': {'range': [None, 100], 'tickwidth': 1, 'tickcolor': "darkblue"},
            'bar': {'color': "darkblue"},
            'bgcolor': "white",
            'borderwidth': 2,
            'bordercolor': "gray",
            'steps': [
                {'range': [0, 40], 'color': '#fee2e2'},
                {'range': [40, 70], 'color': '#fef3c7'},
                {'range': [70, 100], 'color': '#d1fae5'}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 70
            }
        }
    ))
    
    fig.update_layout(
        height=300,
        margin=dict(l=20, r=20, t=50, b=20),
        paper_bgcolor="rgba(0,0,0,0)",
        font={'color': "darkblue", 'family': "Arial"}
    )
    
    return fig

def create_skills_chart(matched_skills: List[str], missing_skills: List[str]):
    """Create a bar chart comparing matched vs missing skills"""
    data = {
        'Category': ['Matched Skills', 'Missing Skills'],
        'Count': [len(matched_skills), len(missing_skills)],
        'Color': ['#10b981', '#ef4444']
    }
    
    fig = px.bar(
        data,
        x='Category',
        y='Count',
        color='Category',
        color_discrete_map={'Matched Skills': '#10b981', 'Missing Skills': '#ef4444'},
        text='Count'
    )
    
    fig.update_layout(
        showlegend=False,
        height=300,
        margin=dict(l=20, r=20, t=20, b=20),
        paper_bgcolor="rgba(0,0,0,0)"
    )
    
    fig.update_traces(textposition='outside')
    
    return fig

def export_report_to_markdown(report_data: Dict) -> str:
    """Export the screening report to Markdown format"""
    md = f"""# Resume Screening Report
    
**Generated:** {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

---

## Candidate Information
- **Name:** {report_data.get('name', 'N/A')}
- **Match Score:** {report_data.get('score', 0)}/100

---

## Skills Analysis

### Matched Skills ({len(report_data.get('matched_skills', []))})
{chr(10).join([f'- {skill}' for skill in report_data.get('matched_skills', [])])}

### Critical Skill Gaps ({len(report_data.get('skill_gaps', []))})
{chr(10).join([f'- {skill}' for skill in report_data.get('skill_gaps', [])])}

---

## Recruiter Summary
{report_data.get('summary', 'N/A')}

---

## Detailed Analysis
{report_data.get('detailed_analysis', 'N/A')}

---

## Recommendation
**Decision:** {report_data.get('recommendation', 'N/A')}
"""
    return md

# ============================================================================
# MAIN APPLICATION
# ============================================================================

def main():
    load_custom_css()
    
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>📋 AI Resume Screening System</h1>
        <p>Powered by CrewAI & Google Gemini | Intelligent Candidate Evaluation</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.image("https://img.icons8.com/fluency/96/resume.png", width=80)
        st.title("⚙️ Configuration")
        
        st.markdown("---")
        
        # Model settings
        st.subheader("🤖 AI Model")
        st.info(f"**Model:** {os.getenv('MODEL_NAME', 'gpt-4o-mini')}")
        st.info(f"**Temperature:** {os.getenv('MODEL_TEMPERATURE', '0.3')}")
        
        st.markdown("---")
        
        # Scoring weights
        st.subheader("⚖️ Scoring Weights")
        skills_weight = st.slider("Skills Match", 0, 100, 40, help="Weight for skills alignment")
        experience_weight = st.slider("Experience", 0, 100, 35, help="Weight for experience relevance")
        projects_weight = st.slider("Projects", 0, 100, 25, help="Weight for project portfolio")
        
        total_weight = skills_weight + experience_weight + projects_weight
        if total_weight != 100:
            st.warning(f"⚠️ Weights sum to {total_weight}%. Adjust to 100%.")
        
        st.markdown("---")
        
        # About
        st.subheader("ℹ️ About")
        st.markdown("""
        This system uses AI agents to:
        - Parse resumes automatically
        - Match against job requirements
        - Provide hiring recommendations
        """)
    
    # Main content tabs
    tab1, tab2, tab3 = st.tabs(["📄 Screen Resume", "📊 Batch Processing", "📚 Help"])
    
    with tab1:
        screen_single_resume(skills_weight, experience_weight, projects_weight)
    
    with tab2:
        batch_processing()
    
    with tab3:
        show_help()

def screen_single_resume(skills_weight, experience_weight, projects_weight):
    """Single resume screening interface"""
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("📤 Upload Resume")
        uploaded_file = st.file_uploader(
            "Choose a resume file",
            type=['pdf', 'docx', 'txt'],
            help="Supported formats: PDF, DOCX, TXT"
        )
        
        if uploaded_file:
            st.success(f"✅ File uploaded: {uploaded_file.name}")
            
            # Parse resume
            with st.spinner("🔍 Parsing resume..."):
                parser = ResumeParser()
                resume_text = parser.extract_text(uploaded_file)
                
            with st.expander("📄 View Extracted Text"):
                st.text_area("Resume Content", resume_text, height=200)
    
    with col2:
        st.subheader("📋 Job Description")
        job_description = st.text_area(
            "Paste the job description here",
            height=300,
            placeholder="""Example:
Senior Backend Engineer - Python/AI

Required Skills:
- 5+ years Python development
- FastAPI or Django experience
- PostgreSQL and Redis
- Docker and Kubernetes
- LLM integration experience
            """,
            help="Provide detailed job requirements for accurate matching"
        )
    
    st.markdown("---")
    
    # Process button
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        process_button = st.button("🚀 Analyze Resume", use_container_width=True)
    
    if process_button:
        if not uploaded_file:
            st.error("❌ Please upload a resume file")
            return
        
        if not job_description.strip():
            st.error("❌ Please provide a job description")
            return
        
        # Run the screening pipeline
        with st.spinner("🤖 AI agents are analyzing the candidate..."):
            try:
                llm = initialize_llm()
                
                # Create agents
                extraction_agent, recruiter_agent = create_agents(llm)
                
                # Create tasks
                extraction_task, ranking_task = create_tasks(
                    extraction_agent,
                    recruiter_agent,
                    resume_text,
                    job_description,
                    skills_weight,
                    experience_weight,
                    projects_weight
                )
                
                # Create and run crew
                crew = Crew(
                    agents=[extraction_agent, recruiter_agent],
                    tasks=[extraction_task, ranking_task],
                    process=Process.sequential,
                    verbose=False
                )
                
                result = crew.kickoff()
                
                # Display results
                display_results(result, resume_text, job_description)
                
            except Exception as e:
                st.error(f"❌ Error during analysis: {str(e)}")
                st.exception(e)

def parse_evaluation_report(report_text: str) -> Dict:
    """Parse the Markdown evaluation report from CrewAI"""
    try:
        data = {
            'name': 'Candidate',
            'score': 0,
            'matched_skills': [],
            'skill_gaps': [],
            'summary': '',
            'detailed_analysis': '',
            'recommendation': 'UNKNOWN'
        }
        
        lines = report_text.split('\n')
        current_section = None
        
        for line in lines:
            line = line.strip()
            
            # Extract match score
            if 'Match Score:' in line and '/' in line:
                try:
                    score_text = line.split('Match Score:')[1].split('/')[0].strip()
                    data['score'] = int(score_text)
                except:
                    pass
            
            # Extract matched skills
            if line.startswith('## Matched Skills') or line.startswith('### Matched Skills'):
                current_section = 'matched_skills'
                continue
            elif current_section == 'matched_skills' and line.startswith('-'):
                skill = line[1:].strip()
                if skill and not skill.startswith('Skill'):
                    data['matched_skills'].append(skill)
            
            # Extract skill gaps
            elif line.startswith('## Critical Skill Gaps') or line.startswith('### Critical Skill Gaps'):
                current_section = 'skill_gaps'
                continue
            elif current_section == 'skill_gaps' and (line.startswith('1.') or line.startswith('2.') or line.startswith('3.')):
                gap = line[3:].strip()  # Remove the number and dot
                if gap and '**' in gap:
                    gap = gap.split('**')[1].split('**')[0]  # Extract text between **
                data['skill_gaps'].append(gap)
            
            # Extract recruiter summary
            elif line.startswith('## Recruiter Summary') or line.startswith('### Recruiter Summary'):
                current_section = 'summary'
                continue
            elif current_section == 'summary' and line and not line.startswith('#'):
                if data['summary']:
                    data['summary'] += ' ' + line
                else:
                    data['summary'] = line
            
            # Detailed analysis sections
            elif line.startswith('### Strengths') or line.startswith('### Weaknesses') or line.startswith('### Growth Potential'):
                current_section = 'detailed_analysis'
                if data['detailed_analysis']:
                    data['detailed_analysis'] += '\n\n' + line
                else:
                    data['detailed_analysis'] = line
                continue
            elif current_section == 'detailed_analysis' and line.startswith('-'):
                data['detailed_analysis'] += '\n' + line
            
            # Extract recommendation
            elif 'Hiring Recommendation' in line or '## Hiring Recommendation' in line:
                current_section = 'recommendation'
                continue
            elif current_section == 'recommendation' and '**Decision:**' in line:
                if 'STRONG RECOMMEND' in line.upper():
                    data['recommendation'] = 'STRONG RECOMMEND'
                elif 'RECOMMEND FOR INTERVIEW' in line.upper():
                    data['recommendation'] = 'RECOMMEND FOR INTERVIEW'
                elif 'CONSIDER WITH RESERVATIONS' in line.upper():
                    data['recommendation'] = 'CONSIDER WITH RESERVATIONS'
                elif 'NOT RECOMMENDED' in line.upper():
                    data['recommendation'] = 'NOT RECOMMENDED'
        
        # Fallback parsing if structured parsing failed
        if data['score'] == 0:
            import re
            score_match = re.search(r'Match Score:\s*(\d+)/100', report_text, re.IGNORECASE)
            if score_match:
                data['score'] = int(score_match.group(1))
        
        return data
        
    except Exception as e:
        st.error(f"Error parsing report: {e}")
        return None

def display_results(result, resume_text, job_description):
    """Display the screening results"""
    
    st.markdown("---")
    st.header("📊 Screening Results")
    
    # Parse the actual CrewAI result
    try:
        # The result should be a string containing the Markdown report
        result_text = str(result)
        
        # Parse the Markdown report to extract data
        parsed_data = parse_evaluation_report(result_text)
        
        # If parsing fails, show raw result
        if not parsed_data:
            st.warning("⚠️ Could not parse AI response. Showing raw output:")
            st.code(result_text, language="markdown")
            return
            
    except Exception as e:
        st.error(f"❌ Error parsing results: {e}")
        st.code(str(result), language="markdown")
        return
    
    # Score gauge
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        fig = create_score_gauge(parsed_data['score'])
        st.plotly_chart(fig, use_container_width=True)
    
    # Metrics row
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Match Score", f"{parsed_data['score']}/100", delta="vs average")
    
    with col2:
        st.metric("Matched Skills", len(parsed_data['matched_skills']), delta=f"{len(parsed_data['matched_skills'])} found")
    
    with col3:
        st.metric("Skill Gaps", len(parsed_data['skill_gaps']), delta=f"{len(parsed_data['skill_gaps'])} identified")
    
    with col4:
        recommendation_color = "🟢" if "RECOMMEND" in parsed_data['recommendation'] else "🟡" if "CONSIDER" in parsed_data['recommendation'] else "🔴"
        st.metric("Decision", recommendation_color, parsed_data['recommendation'].split()[0])
    
    st.markdown("---")
    
    # Skills analysis
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("✅ Matched Skills")
        if parsed_data['matched_skills']:
            for skill in parsed_data['matched_skills']:
                st.markdown(f"- ✓ {skill}")
        else:
            st.info("No matched skills identified")
    
    with col2:
        st.subheader("❌ Critical Skill Gaps")
        if parsed_data['skill_gaps']:
            for gap in parsed_data['skill_gaps']:
                st.markdown(f"- ✗ {gap}")
        else:
            st.success("No critical skill gaps identified")
    
    # Skills chart
    if parsed_data['matched_skills'] or parsed_data['skill_gaps']:
        fig = create_skills_chart(parsed_data['matched_skills'], parsed_data['skill_gaps'])
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Recruiter summary
    st.subheader("📝 Recruiter Summary")
    if parsed_data['summary']:
        st.info(parsed_data['summary'])
    else:
        st.info("Summary not available")
    
    # Detailed analysis
    with st.expander("🔍 View Detailed Analysis"):
        if parsed_data['detailed_analysis']:
            st.write(parsed_data['detailed_analysis'])
        else:
            st.write("Detailed analysis not available")
    
    # Export options
    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        markdown_report = export_report_to_markdown(parsed_data)
        st.download_button(
            "📥 Download Report (MD)",
            markdown_report,
            file_name=f"screening_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md",
            mime="text/markdown"
        )
    
    with col2:
        st.download_button(
            "📥 Download Report (JSON)",
            json.dumps(parsed_data, indent=2),
            file_name=f"screening_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
            mime="application/json"
        )

def batch_processing():
    """Batch resume processing interface"""
    st.subheader("📊 Batch Resume Processing")
    st.info("🚧 Feature coming soon! Upload multiple resumes and process them in batch.")
    
    uploaded_files = st.file_uploader(
        "Upload multiple resumes",
        type=['pdf', 'docx', 'txt'],
        accept_multiple_files=True
    )
    
    if uploaded_files:
        st.success(f"✅ {len(uploaded_files)} files uploaded")
        
        # Show file list
        df = pd.DataFrame({
            'File Name': [f.name for f in uploaded_files],
            'Size (KB)': [f.size / 1024 for f in uploaded_files],
            'Status': ['Pending'] * len(uploaded_files)
        })
        
        st.dataframe(df, use_container_width=True)

def show_help():
    """Help and documentation"""
    st.subheader("📚 User Guide")
    
    st.markdown("""
    ### How to Use
    
    1. **Upload Resume**: Support for PDF, DOCX, and TXT formats
    2. **Provide Job Description**: Paste the complete JD with required skills
    3. **Adjust Weights** (Optional): Customize scoring weights in sidebar
    4. **Analyze**: Click the analyze button to start AI processing
    5. **Review Results**: Get match score, skill gaps, and recommendations
    6. **Export Report**: Download results in Markdown or JSON format
    
    ### Scoring System
    
    - **Skills Match (40%)**: Alignment with required technical skills
    - **Experience (35%)**: Relevance of work history
    - **Projects (25%)**: Quality and relevance of project portfolio
    
    ### Match Score Interpretation
    
    - **80-100**: Excellent match - Strongly recommend
    - **60-79**: Good match - Recommend for interview
    - **40-59**: Moderate match - Consider with reservations
    - **0-39**: Poor match - Not recommended
    
    ### Tips for Best Results
    
    - Provide detailed job descriptions with specific requirements
    - Include both required and nice-to-have skills in JD
    - Ensure resume files are text-readable (not scanned images)
    - Use clear, structured job descriptions
    
    ### Troubleshooting
    
    - **API Error**: Check your OpenAI API key in .env file
    - **Parsing Error**: Ensure resume is in supported format
    - **Low Scores**: Review JD clarity and resume quality
    """)

if __name__ == "__main__":
    main()
