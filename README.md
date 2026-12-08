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
│   ├── engine.py
│   ├── errors.py
│   ├── llm/
│   │   ├── adapter.py
│   │   └── registry.py
│   ├── tokenizer/
│   │   ├── vocabulary.py
│   │   ├── encoder.py
│   │   └── decoder.py
│   ├── grammar/
│   │   ├── compiler.py
│   │   ├── state.py
│   │   └── primitives.py
│   ├── generation/
│   │   ├── decoder.py
│   │   ├── masking.py
│   │   ├── cache.py
│   │   └── recovery.py
│   ├── validation/
│   │   ├── schema.py
│   │   └── output.py
│   └── visualization/
│       └── trace.py
├── llm_sdk/
├── tests/
├── data/
│   └── input/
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
