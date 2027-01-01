# Provider boundaries and transactional chat

## Design

App selects mock or opt-in live provider; WellnessAssistant trims and bounds inputs, copies context and appends a user/assistant pair only after a valid reply. JSON parsing rejects malformed output; the mock provider uses no network.

## Reproduce

Use Python 3.12. All examples use educational data; no credentials or real personal data are required.

```sh
python -m pip install -r requirements.txt
python test_assistant.py
python -m unittest -v test_demo_ui
```

## Container demo

```sh
docker build -t portfolio-demo .
docker run --rm -p 127.0.0.1:8501:8501 portfolio-demo
```
Open http://localhost:8501. Bind only to localhost for review; not a public service.

## Evidence and boundaries

54 offline checks now cover request transport, bounded history, failure rollback and malformed provider response structures. Streamlit UI coverage is separate. No live answer-quality or medical validation.

## Next validation

Keep live mode opt-in; use synthetic review prompts and record human-reviewed outputs without private data.

See [CI runs](https://github.com/varunburma01/ai-sleep-wellness-assistant/actions) for commit-specific test and container status.
