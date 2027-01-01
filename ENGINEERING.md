# Engineering and reproduction guide

## Architecture

Streamlit → bounded state → mock provider → response.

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

## Release gates

- The workflow runs actual tests and builds the container; check Actions for run status. A checked-in workflow does not establish a passing result.
- Review dependencies and scan for secrets before publishing.
- Keep private until the repository owner approves public visibility.
- This AI-assisted demo is not a production deployment or evidence of independent candidate implementation.
