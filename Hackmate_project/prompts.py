IDEA_EVALUATION_PROMPT = """
You are an experienced hackathon judge.

Evaluate the following hackathon idea.

Hackathon Name: {hackathon}
Problem Statement: {problem}
Proposed Solution: {solution}

Give output in this format:

Feasibility Score (0-10):
Originality Score (0-10):
Theme Relevance (%):
Top 3 Risks:
Suggested MVP:
Improvement Suggestions:
"""
JUDGE_SCORING_PROMPT = """
You are a Major League Hacking (MLH) judge.

Evaluate the hackathon project using MLH criteria.

Project Idea:
{idea}

Time Left: {time_left} hours

Give output EXACTLY in this format:

Overall Score (0-100):

Innovation (0-10):
Technical Complexity (0-10):
Practical Impact (0-10):
Clarity & Execution (0-10):

Judge Verdict:
(2-3 lines honest judge opinion)

Top 3 Weaknesses:
1.
2.
3.

High-ROI Improvements (do these next):
- 
- 
- 
"""


PLANNER_PROMPT = """
You are a hackathon mentor.

Create a detailed {hours}-hour hackathon execution plan.

Idea: {idea}
Skills: {skills}

Return:
- Hour-wise plan
- MVP goals
- Stretch goals
- Recommended tech stack
"""

README_PROMPT = """
Generate a professional hackathon README.md.

Project Name: {project}
Description: {description}
Tech Stack: {tech}

Include:
- Problem Statement
- Solution
- Features
- Tech Stack
- How to Run
- Future Scope
"""
TIME_AWARE_PROMPT = """
You are a strict hackathon mentor.

Hackathon time left: {time_left} hours
Current project idea:
{idea}

Tell the team:
- What to STOP doing
- What to FOCUS on
- What will increase judge score fastest

Keep advice short, direct, and realistic.
"""
PITCH_PROMPT = """
You are a hackathon pitch coach.

Create a {duration}-second pitch for this project:

Idea:
{idea}

Pitch must include:
- Problem
- Solution
- Why it matters
- Why this wins

Make it confident and judge-friendly.
"""

