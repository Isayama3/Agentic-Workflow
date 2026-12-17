#!/usr/bin/env python3
"""
Safety Guard Hook (Tool-Agnostic: Antigravity + Claude Code)

Inspects shell commands before execution and blocks/gates violations of
non-negotiable workspace rules:
  1. Destructive DB commands (migrate:fresh, db:wipe, drop database) -> DENY
  2. Destructive git commands on uncommitted work (reset, clean, stash, restore, checkout --) -> DENY
  3. Reading/printing .env secrets -> DENY
  4. Unscoped full test suite runs (artisan test / flutter test without target) -> DENY
  5. git commit / git push -> FORCE_ASK (Antigravity) / BLOCK with reminder (Claude Code)

Supported stdin formats:
  - Antigravity PreToolUse: {"toolCall": {"args": {"CommandLine": "..."}}, "hookEventName": "PreToolUse", ...}
  - Claude Code PreToolUse: {"tool_input": {"command": "..."}, ...}
"""

import json
import re
import sys


DENY_RULES = [
    (
        re.compile(r"\b(migrate:fresh|migrate:reset|db:wipe)\b", re.IGNORECASE),
        "Blocked by DB safety rule: never run migrate:fresh, migrate:reset, or db:wipe without explicit owner approval.",
    ),
    (
        re.compile(r"\bdrop\s+(database|schema|table)\b", re.IGNORECASE),
        "Blocked by DB safety rule: destructive SQL DROP requires explicit owner approval.",
    ),
    (
        re.compile(r"\bgit\s+(reset|clean|stash|restore)\b"),
        "Blocked by git hygiene rule: never run git reset, clean, stash, or restore on uncommitted work.",
    ),
    (
        re.compile(r"\bgit\s+checkout\s+(--\s+|\.)"),
        "Blocked by git hygiene rule: never discard uncommitted changes with git checkout.",
    ),
    (
        re.compile(r"\b(cat|head|tail|less|more|sed|awk|grep)\b[^\n]*\B\.env(\b|\.[a-z]+)"),
        "Blocked by security rule: never print or inspect .env secret files.",
    ),
]

ASK_RULES = [
    (
        re.compile(r"\bgit\s+(commit|push)\b"),
        "Release gate: never commit or push unless the user explicitly asked.",
    ),
]


def is_unscoped_full_test_suite(cmd: str) -> str | None:
    """Detect unscoped `php artisan test` or `flutter test` calls."""
    # Check php artisan test without --filter and without a test path argument
    m = re.search(r"\bphp\s+artisan\s+test\b([^;&|\n]*)", cmd)
    if m:
        args = m.group(1)
        has_filter = "--filter" in args
        has_file = bool(re.search(r"(?:tests/|Test\.php)", args))
        if not has_filter and not has_file:
            return (
                "Blocked by testing policy: run targeted tests only "
                "(e.g. `php artisan test --filter=SomeTest` or specify a test file). "
                "Never run the full suite unless explicitly asked."
            )

    # Check flutter test without a test path or --name
    m = re.search(r"\bflutter\s+test\b([^;&|\n]*)", cmd)
    if m:
        args = m.group(1)
        has_name = "--name" in args or "-n " in args
        has_file = bool(re.search(r"(?:test/|_test\.dart)", args))
        if not has_name and not has_file:
            return (
                "Blocked by testing policy: run targeted tests only "
                "(e.g. `flutter test test/path/to/file_test.dart`). "
                "Never run the full suite unless explicitly asked."
            )

    return None


def evaluate(cmd: str) -> tuple[str, str]:
    """Return (decision, reason) where decision is 'allow', 'deny', or 'force_ask'."""
    for pattern, reason in DENY_RULES:
        if pattern.search(cmd):
            return "deny", reason

    suite_reason = is_unscoped_full_test_suite(cmd)
    if suite_reason:
        return "deny", suite_reason

    for pattern, reason in ASK_RULES:
        if pattern.search(cmd):
            return "force_ask", reason

    return "allow", ""


def main() -> None:
    raw = sys.stdin.read().strip()
    if not raw:
        sys.exit(0)

    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        sys.exit(0)

    # Detect Antigravity vs Claude Code payload shape
    is_antigravity = "toolCall" in payload or "hookEventName" in payload
    if is_antigravity:
        args = payload.get("toolCall", {}).get("args", {}) or {}
        cmd = args.get("CommandLine") or args.get("command") or ""
    else:
        tool_input = payload.get("tool_input", {}) or {}
        cmd = tool_input.get("command") or ""

    if not cmd:
        if is_antigravity:
            print("{}")
        sys.exit(0)

    decision, reason = evaluate(cmd)

    if is_antigravity:
        if decision == "allow":
            print("{}")
        else:
            print(json.dumps({"decision": decision, "reason": reason}))
        sys.exit(0)
    else:
        # Claude Code: exit 0 allows, exit 2 blocks with stderr message
        if decision == "allow":
            sys.exit(0)
        print(reason, file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
