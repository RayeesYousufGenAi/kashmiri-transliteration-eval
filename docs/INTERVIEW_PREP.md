# Interview Preparation — `kashmiri-transliteration-eval`

- **Category:** Multilingual AI and Linguistics
- **Target Role:** Kashmiri Language Expert
- **Problem Solved:** Normalizes Romanized Kashmiri/Urdu/Hindi strings and measures token-level accuracy against reference transliterations.
- **Testing Strategy:** Deterministic offline tests (`1/1` passing via `PYTHONPATH=src python3 -m unittest discover -s tests -v`).
- **Security & Privacy:** No hardcoded credentials; operates on synthetic or isolated test fixtures.
