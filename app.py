import json
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Krillion Dive", page_icon="🦐", layout="wide")

with open("index.html", "r", encoding="utf-8") as f:
    html_code = f.read()

with open("questions.json", "r", encoding="utf-8") as f:
    questions_json = f.read()

html_code = html_code.replace(
    "fetch('./questions.json').then(r => r.json()).then(d => { if (Array.isArray(d) && d.length && d[0].answers) questions = d; }).catch(() => {});",
    f"questions = {questions_json}; activeDeck = pickRandomDeck();"
)

components.html(html_code, height=820, scrolling=True)
