# Sleep & Wellness Conversational Assistant — Educational Demo

A Streamlit chat demonstration designed to explore conversation state, input boundaries and provider failures. The default mock provider supports offline testing without sending user data to an external service. Not a medical or clinical product; no real user health data is included.

## Setup
Python 3.12. `python -m pip install -r requirements.txt`, then `python -m streamlit run app.py`. Mock mode is default and requires no credentials. The optional OpenAI Responses API adapter requires user-supplied `OPENAI_API_KEY` and `OPENAI_MODEL`. Do not commit secrets or input sensitive health information; live calls can cost money. Live model outputs are NOT validated.

## Architecture
`app.py` → `WellnessAssistant` (bounded input/history + transactional turn updates) → mock or optional HTTP JSON provider. Failed responses cannot append a partial turn. `test_assistant.py` injects fake providers and mocked HTTP responses; no external calls.

## Tests
Run `python test_assistant.py` (stdlib only). See `current_tests.txt` and `test_results.json` for a fresh exact result. 50 original tests exercise successful requests (15), invalid inputs (10), history handling (10), provider failure (10), and API JSON parsing (5). Passing tests measure software behavior only, NOT live LLM answer accuracy, medical correctness, response relevance or production performance.

## Limitations
A mock provider deliberately does not generate real advice. Optional live mode is not evaluated or safety-certified. UI smoke tests from earlier work are historical, not a new deployment. Do not use for diagnosis. Further work: add reviewed safeguards and evaluate live responses separately.

## Engineering guide
See [engineering and reproduction guide](ENGINEERING.md) for CI, container usage, and release gates.

## Development note
Development of this educational prototype included AI assistance. The mock software tests are recorded evidence; personal validation and live-provider evaluation remain separate tasks.

### January 2027 parser update
54 offline tests passed locally, including four added malformed output cases. Streamlit UI and live API results are not included in this local count.

Personal reproduction and extension tasks: [contribution record](https://github.com/varunburma01/portfolio-project-roadmap/blob/main/CONTRIBUTIONS.md#wellness-assistant).
