#********************************
#1.BASE LAYOUT
#********************************
import streamlit as st
from utils import gemini_response
from prompts import IDEA_EVALUATION_PROMPT, PLANNER_PROMPT, README_PROMPT
from prompts import (
    IDEA_EVALUATION_PROMPT,
    PLANNER_PROMPT,
    README_PROMPT,
    JUDGE_SCORING_PROMPT,
    TIME_AWARE_PROMPT,
    PITCH_PROMPT
)

from utils import gemini_response, calculate_progress

st.set_page_config(
    page_title="HackMate AI",
    layout="wide"
)

st.markdown("<h1 style='text-align:center;'>🧠 HACKMATE</h1>", unsafe_allow_html=True)
st.markdown("<h4 style='text-align:center;'>Your true companion for hacking hackathons</h4>", unsafe_allow_html=True)

st.divider()
#********************************
#2.INPUT SECTION
#********************************
st.subheader("🚀 Hackathon Details")

hackathon = st.text_input("Hackathon Name")
problem = st.text_area("Problem Statement")
solution = st.text_area("Your Solution / Idea")
skills = st.text_input("Your Skills (comma separated)")
hours = st.selectbox("Hackathon Duration (hours)", [24, 48, 72])
#********************************
#3.IDEA EVALUATION  (RESULTS)
#********************************
if st.button("🔍 Evaluate My Idea"):
    prompt = IDEA_EVALUATION_PROMPT.format(
        hackathon=hackathon,
        problem=problem,
        solution=solution
    )

    with st.spinner("Judges are evaluating your idea..."):
        result = gemini_response(prompt)

    st.subheader("📊 Evaluation Results")
    st.markdown(result)

#********************************
#4.HACKATHON PLANNER
#********************************
if st.button("🛠️ Generate Hack Plan"):
    plan_prompt = PLANNER_PROMPT.format(
        hours=hours,
        idea=solution,
        skills=skills
    )

    with st.spinner("Generating your hackathon roadmap..."):
        plan = gemini_response(plan_prompt)

    st.subheader("🕒 Your Hackathon Plan")
    st.markdown(plan)

#********************************
#5.README GENERATOR
#********************************
st.subheader("📄 Auto README Generator")

project = st.text_input("Project Name")
tech = st.text_input("Tech Stack Used")

if st.button("📘 Generate README"):
    readme_prompt = README_PROMPT.format(
        project=project,
        description=solution,
        tech=tech
    )

    with st.spinner("Writing README like a finalist..."):
        readme = gemini_response(readme_prompt)

    st.code(readme, language="markdown")

#********************************
#6.PROGRESS TRACKER
#********************************
st.subheader("✅ Hackathon Progress Tracker")

tasks = {
    "Clear problem statement": st.checkbox("Problem is clearly defined"),
    "Core feature works": st.checkbox("Core feature implemented"),
    "UI usable": st.checkbox("UI is clean & usable"),
    "Demo ready": st.checkbox("Demo flow prepared"),
    "README complete": st.checkbox("README finalized")
}

progress = calculate_progress(tasks)
st.progress(progress)

st.caption(f"Completion Level: {int(progress*100)}%")


#********************************
#7.ADVISE OF A FRIEND
#********************************
if st.button("💬 Get Friendly Advice"):
    advice_prompt = f"Give friendly advice to improve this hackathon project:\n{solution}"
    advice = gemini_response(advice_prompt)
    st.info(advice)

#********************************
#8.TIME INPUT
#********************************
time_left = st.slider(
    "⏳ Hours Left Right Now",
    min_value=1,
    max_value=hours,
    value=hours
)

#********************************
#9.JUDGE SCORING
#********************************
if st.button("🧑‍⚖️ Judge My Project"):
    judge_prompt = JUDGE_SCORING_PROMPT.format(
        idea=solution,
        time_left=time_left
    )

    with st.spinner("MLH judges are reviewing..."):
        judge_result = gemini_response(judge_prompt)

    st.subheader("🏆 MLH Judge Evaluation")
    st.markdown(judge_result)

#********************************
#10.TIME AWARENESS
#********************************
if st.button("⏱️ What Should I Do Now?"):
    time_prompt = TIME_AWARE_PROMPT.format(
        time_left=time_left,
        idea=solution
    )

    advice = gemini_response(time_prompt)
    st.warning(advice)

#********************************
#11.PITCH GENERATOR
#********************************
st.subheader("🎤 Pitch Generator")

pitch_duration = st.selectbox("Pitch Duration", [30, 60, 120])

if st.button("🎯 Generate Winning Pitch"):
    pitch_prompt = PITCH_PROMPT.format(
        duration=pitch_duration,
        idea=solution
    )

    pitch = gemini_response(pitch_prompt)
    st.success(pitch)

