import json
import urllib.request
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Krillion Dive", page_icon="🦐", layout="wide")

TIER_POINTS = {
    "plankton": 10,
    "too clever": 15,
    "schooler": 30,
    "rare": 60,
    "deep cut": 85,
    "one in a krillion": 100,
}

@st.cache_data(ttl=3600)
def load_krillion_questions():
    raw_url = "https://githubusercontent.com"
    try:
        with urllib.request.urlopen(raw_url, timeout=8) as resp:
            dives = json.loads(resp.read().decode("utf-8"))

        converted = []
        seen_prompts = set()

        for dive in dives:
            for item in dive.get("prompts", []):
                prompt_text = item.get("q", "").strip()
                if not prompt_text or prompt_text in seen_prompts:
                    continue

                answers_map = {}
                for tier in item.get("tiers", []):
                    tier_name = tier.get("name", "").strip().lower()
                    pts = TIER_POINTS.get(tier_name)
                    if not pts:
                        continue
                    for pick in tier.get("picks", []):
                        clean = "".join(ch for ch in pick.strip().lower() if ch.isalnum() or ch == " ").strip()
                        if clean:
                            answers_map[clean] = pts

                if answers_map:
                    seen_prompts.add(prompt_text)
                    converted.append({"prompt": prompt_text, "answers": answers_map})

        if converted:
            return json.dumps(converted)
    except Exception:
        pass

    return "[]"

with open("index.html", "r", encoding="utf-8") as f:
    html_code = f.read()

questions_json = load_krillion_questions()
groq_key = st.secrets.get("GROQ_API_KEY", "")

override_script = f"""
<script>
  window.GROQ_API_KEY = {json.dumps(groq_key)};
  const loadedDives = {questions_json};
  if (Array.isArray(loadedDives) && loadedDives.length > 0) {{
    if (typeof questions !== 'undefined') questions = loadedDives;
    if (typeof allQuestions !== 'undefined') allQuestions = loadedDives;
    if (typeof pickRandomDeck === 'function') activeDeck = pickRandomDeck();
  }}
</script>
</body>
"""

html_code = html_code.replace("</body>", override_script)
components.html(html_code, height=820, scrolling=True)
