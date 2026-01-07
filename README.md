# debate-engine

AI debate engine — steelmanned pro/con arguments with evidence ratings and synthesis for any topic

## Setup
```bash
cp .env.example .env  # add ANTHROPIC_API_KEY
pip install -r requirements.txt
uvicorn src.api:app --reload
```
