import os
import re
import json
import anthropic

client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))


def generate_debate(topic: str, depth: str = "standard") -> dict:
    depth_map = {"quick": 2, "standard": 3, "deep": 5}
    num_args = depth_map.get(depth, 3)

    prompt = f"""You are a rigorous debate moderator generating a balanced, steelmanned debate.
Topic: "{topic}"
Arguments per side: {num_args}

Respond ONLY with valid JSON:
{{
  "topic": "string",
  "context": "2-sentence background on the topic",
  "pro": {{
    "thesis": "string — strongest pro position statement",
    "arguments": [
      {{"point": "string", "evidence": "string — specific data/study/example", "strength": "strong|moderate|weak"}}
    ],
    "conclusion": "string"
  }},
  "con": {{
    "thesis": "string — strongest con position statement",
    "arguments": [
      {{"point": "string", "evidence": "string — specific data/study/example", "strength": "strong|moderate|weak"}}
    ],
    "conclusion": "string"
  }},
  "key_tensions": ["string — the core unresolved disagreement"],
  "verdict": "string — balanced synthesis noting which side has stronger empirical support and why"
}}

Rules: Steelman both sides. Use real evidence. No strawmen. Strength rating reflects quality of evidence."""

    response = client.messages.create(
        model="claude-opus-4-6",
        max_tokens=2500,
        messages=[{"role": "user", "content": prompt}],
    )
    raw = response.content[0].text.strip()
    raw = re.sub(r"^```[a-z]*\n?", "", raw)
    raw = re.sub(r"\n?```$", "", raw)
    return json.loads(raw)
