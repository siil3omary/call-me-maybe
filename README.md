# call-me-maybe

Constrained function-calling pipeline for small language models.

## Project Structure

```text
call-me-maybe/
├── src/
│   ├── __init__.py
│   ├── __main__.py
│   ├── cli.py
│   ├── models.py
│   ├── loader.py
│   ├── llm.py
│   ├── tokenizer.py
│   ├── grammar.py
│   ├── decoder.py
│   ├── validator.py
│   └── engine.py
├── llm_sdk/
├── data/
│   └── input/
│       ├── functions_definition.json
│       └── function_calling_tests.json
├── pyproject.toml
├── uv.lock
├── Makefile
├── .gitignore
└── README.md
```

## Usage

```bash
make install
make run
```
