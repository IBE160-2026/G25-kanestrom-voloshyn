"""Every API error code has a translation in both interface languages (FR-29, AD-26).

The SPA shows `errors.<code>` from `frontend/src/i18n/{en,nb}.json` and never the server's
`message`. This test reads every code the backend can send: the code argument of `AppError(...)`,
`error_response(...)`, `jobs.JobFailed(...)` and AppError subclasses' `super().__init__(...)`
(positional or `code=`), every `{"code": ...}` dict (the chat stream's error events), and the HTTP
status mapping in `app/errors.py`. A code given as a module-level string constant is resolved within
its module. A new code fails here until it gets a translation or is put on the allowlist below on purpose.
"""

import ast
import json
from pathlib import Path

import pytest

from app.errors import _HTTP_CODES

ROOT = Path(__file__).resolve().parents[2]
APP = ROOT / "backend" / "app"
I18N = ROOT / "frontend" / "src" / "i18n"

CALLS = {"AppError": 1, "error_response": 1, "__init__": 1, "JobFailed": 0}  # call name -> code position

# Codes the SPA acts on without showing their own text.
HANDLED_WITHOUT_TEXT = {
    "google_takeover": "signs the student out to Login with the takeover notice (client.js)",
    "flashcard_set_ended": "reloads the ended set (FlashcardSession.jsx)",
    "review_in_progress": "follows the round already being made (ReviewStart.jsx)",
    "chat_busy": "the generic error is enough: Send is disabled while an answer streams (Story 7.5)",
    "link_failed": "the generic error is enough for a failed Google link (Story 7.5)",
}


def _module_constants(tree: ast.Module) -> dict[str, str]:
    """Module-level `NAME = "snake_code"` assignments."""
    found = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    found[target.id] = node.value.value
    return found


def _codes_in(source: str) -> set[str]:
    tree = ast.parse(source)
    constants = _module_constants(tree)

    def resolve(node: ast.AST | None) -> str | None:
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            return node.value
        if isinstance(node, ast.Name):
            return constants.get(node.id)
        return None

    codes: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            name = getattr(node.func, "id", None) or getattr(node.func, "attr", None)
            if name not in CALLS:
                continue
            position = CALLS[name]
            arg = node.args[position] if len(node.args) > position else None
            arg = arg or next((k.value for k in node.keywords if k.arg == "code"), None)
            if (code := resolve(arg)) is not None:
                codes.add(code)
        elif isinstance(node, ast.Dict):
            for key, value in zip(node.keys, node.values, strict=True):
                if isinstance(key, ast.Constant) and key.value == "code" and (code := resolve(value)) is not None:
                    codes.add(code)
    return codes


def _raised_codes() -> set[str]:
    codes = set(_HTTP_CODES.values()) | {"http_error"}  # the mapping's fallback (errors.py)
    for path in APP.rglob("*.py"):
        codes |= _codes_in(path.read_text(encoding="utf-8"))
    return {code for code in codes if code.isidentifier() and code == code.lower()}


def _catalogue(lng: str) -> dict[str, str]:
    return json.loads((I18N / f"{lng}.json").read_text(encoding="utf-8"))["errors"]


def test_the_scan_reads_every_way_a_code_is_sent():
    source = """
GONE = "gone_code"
raise AppError(409, "literal_code", "msg")
raise AppError(409, GONE, "msg")
raise AppError(status=409, code="keyword_code", message="msg")
raise jobs.JobFailed(STREAM)
STREAM = "job_code"
yield "error", {"code": "stream_code"}
super().__init__(404, "subclass_code", "msg")
"""
    assert _codes_in(source) == {"gone_code", "literal_code", "keyword_code", "job_code", "stream_code", "subclass_code"}


def test_the_scan_finds_the_codes_it_should():
    codes = _raised_codes()
    assert {"project_read_only", "quota_exceeded", "chat_busy", "not_found", "invalid_request"} <= codes
    assert len(codes) > 30


@pytest.mark.parametrize("lng", ["en", "nb"])
def test_every_error_code_has_a_translation(lng):
    catalogue = _catalogue(lng)
    missing = sorted(code for code in _raised_codes() if code not in catalogue and code not in HANDLED_WITHOUT_TEXT)
    assert missing == []


def test_the_allowlist_names_only_codes_that_are_raised_and_untranslated():
    codes = _raised_codes()
    translated = set(_catalogue("en")) | set(_catalogue("nb"))
    assert sorted(code for code in HANDLED_WITHOUT_TEXT if code not in codes or code in translated) == []
