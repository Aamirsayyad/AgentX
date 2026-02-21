"""
Test CrewAI integration with sample data
"""

import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process
from langchain_google_genai import ChatGoogleGenerativeAI
from agents import create_agents, create_tasks
from sample_data import SAMPLE_RESUME_1, SAMPLE_JOB_DESCRIPTION_1

# Load environment variables
load_dotenv()

def parse_evaluation_report(report_text: str):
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
            elif current_section == 'skill_gaps' and line.startswith('1.') or line.startswith('2.') or line.startswith('3.'):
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
        print(f"Error parsing report: {e}")
        return None

def test_crewai():
    """Test the CrewAI pipeline with sample data"""
    try:
        print("Initializing LLM...")
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            print("GOOGLE_API_KEY not found")
            return

        llm = ChatGoogleGenerativeAI(
            model=os.getenv("MODEL_NAME", "gemini-1.5-flash"),
            temperature=float(os.getenv("MODEL_TEMPERATURE", "0.3")),
            google_api_key=api_key
        )

        print("LLM initialized successfully")

        print("Creating agents...")
        extraction_agent, recruiter_agent = create_agents(llm)
        print("Agents created successfully")

        print("Creating tasks...")
        extraction_task, ranking_task = create_tasks(
            extraction_agent,
            recruiter_agent,
            SAMPLE_RESUME_1,
            SAMPLE_JOB_DESCRIPTION_1,
            skills_weight=40,
            experience_weight=35,
            projects_weight=25
        )
        print("Tasks created successfully")

        print("Running CrewAI pipeline...")
        crew = Crew(
            agents=[extraction_agent, recruiter_agent],
            tasks=[extraction_task, ranking_task],
            process=Process.sequential,
            verbose=True
        )

        result = crew.kickoff()
        print("Pipeline completed successfully")

        print("\n" + "="*50)
        print("RAW RESULTS:")
        print("="*50)
        result_text = str(result)
        print(result_text)
        print("="*50)

        print("\n" + "="*50)
        print("PARSED RESULTS:")
        print("="*50)
        parsed = parse_evaluation_report(result_text)
        if parsed:
            print(f"Score: {parsed['score']}")
            print(f"Matched Skills: {parsed['matched_skills']}")
            print(f"Skill Gaps: {parsed['skill_gaps']}")
            print(f"Recommendation: {parsed['recommendation']}")
            print(f"Summary: {parsed['summary'][:200]}...")
        else:
            print("Parsing failed")

        return result

    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_crewai()