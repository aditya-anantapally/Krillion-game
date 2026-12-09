import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Krillion Dive", page_icon="🦐", layout="wide")

with open("index.html", "r", encoding="utf-8") as f:
    html_code = f.read()

with open("questions.json", "r", encoding="utf-8") as f:
    questions_json = f.read()

override_script = f"""
<script>
  if (typeof questions !== 'undefined') questions = {questions_json};
  if (typeof allQuestions !== 'undefined') allQuestions = {questions_json};
  if (typeof pickRandomDeck === 'function') activeDeck = pickRandomDeck();
</script>
</body>
"""

html_code = html_code.replace("</body>", override_script)

components.html(html_code, height=820, scrolling=True)
