# Sleep & Wellness Conversational Assistant — Educational Demo

Restored AI-assisted December 2026 prototype with newly executed offline tests. A Streamlit chat client separates bounded conversation state from an injectable provider. Not a medical device, clinical product or independent candidate work. No real user health data is included.

## Setup
Python 3.12. `python -m pip install -r requirements.txt`, then `python -m streamlit run app.py`. Mock mode is default and requires no credentials. The optional OpenAI Responses API adapter requires user-supplied `OPENAI_API_KEY` and `OPENAI_MODEL`. Do not commit secrets or input sensitive health information; live calls can cost money. Live model outputs are NOT validated.

## Architecture
`app.py` → `WellnessAssistant` (bounded input/history + transactional turn updates) → mock or optional HTTP JSON provider. Failed responses cannot append a partial turn. `test_assistant.py` injects fake providers and mocked HTTP responses; no external calls.

## Tests
Run `python test_assistant.py` (stdlib only). See `current_tests.txt` and `test_results.json` for a fresh exact result. 50 tests exercise successful requests (15), invalid inputs (10), history handling (10), provider failure (10), and API JSON parsing (5). Passing tests measure software behavior only, NOT live LLM answer accuracy, medical correctness, response relevance or production performance.

## Limitations
A mock provider deliberately does not generate real advice. Optional live mode is not evaluated or safety-certified. UI smoke tests from earlier work are historical, not a new deployment. Do not use for diagnosis. Candidate should reproduce and extend tests before claiming independent implementation.

## Engineering guide
See [engineering and reproduction guide](ENGINEERING.md) for CI, container usage, and release gates.
