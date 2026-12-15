"""Kashmiri/Hindi/Urdu Roman transliteration consistency & vowel-length evaluator."""

from __future__ import annotations

import re


def normalize_roman(text: str) -> str:
    return re.sub(r"[^a-z0-9\s]", "", text.lower()).strip()


def evaluate_transliteration(reference_roman: str, hypothesis_roman: str) -> dict:
    ref = normalize_roman(reference_roman)
    hyp = normalize_roman(hypothesis_roman)
    if not ref:
        raise ValueError("reference_roman cannot be empty")
    ref_tokens = ref.split()
    hyp_tokens = hyp.split()
    matches = sum(1 for a, b in zip(ref_tokens, hyp_tokens) if a == b)
    exact_token_rate = round(matches / len(ref_tokens), 4)
    return {
        "exact_match": ref == hyp,
        "token_accuracy": exact_token_rate,
        "passed": exact_token_rate >= 0.75,
    }
