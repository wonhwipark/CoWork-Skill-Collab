"""Development candidate: ChatGPT-authenticated Codex disposition backend.

No standalone dispatch, polling, GitHub write, API key, or Telegram action.
The installed host orchestrator must first enforce protected account isolation,
subscription-only entitlement, provider exclusivity, frozen review preflight,
and the canonical per-RID create-only reservation/readback. Never wire this
candidate directly to untrusted repository content. A child launch is one
attempt; any ambiguous execution is held, not retried or switched to API.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

import gpt_disposition_actions as bridge

BACKEND = 'CODEX_CHATGPT_SUBSCRIPTION'
MAX_EVENTS = 1_000_000
MAX_RESULT = 100_000
# Do not propagate GitHub, Telegram, API keys, alternate provider URLs,
# proxy tokens or login-token overrides to the model process.
OS_ENV = frozenset({
    'SYSTEMROOT', 'WINDIR', 'SYSTEMDRIVE', 'COMSPEC', 'PATHEXT',
    'PATH', 'TEMP', 'TMP', 'LOCALAPPDATA', 'APPDATA', 'USERPROFILE',
    'HOME', 'LANG', 'LC_ALL',
})


class Hold(RuntimeError):
    pass


def require(ok: bool, reason: str) -> None:
    if not ok:
        raise Hold(reason)


def child_env(parent: dict, codex_home: Path) -> dict:
    require(codex_home.is_absolute() and codex_home.is_dir() and
            not codex_home.is_symlink(), 'CODEX_HOME_NOT_VERIFIED')
    env = {k: v for k, v in parent.items() if k.upper() in OS_ENV}
    env['CODEX_HOME'] = str(codex_home)
    return env


def checked_binary(binary: Path) -> str:
    # A native pinned .exe, not a shell shim or PATH lookup. The host must
    # verify its approved hash, ACL, version, and executable dependency chain.
    require(binary.is_absolute() and binary.is_file() and
            not binary.is_symlink() and binary.suffix.lower() == '.exe',
            'CODEX_BINARY_NOT_VERIFIED')
    return str(binary)


def verify_login(binary: Path, env: dict, cwd: Path) -> None:
    """Non-model status probe; no credentials read, printed or exported."""
    exe = checked_binary(binary)
    try:
        result = subprocess.run([exe, 'login', 'status'], cwd=cwd, env=env,
                                stdin=subprocess.DEVNULL, capture_output=True,
                                timeout=20, check=False, shell=False)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise Hold('CODEX_LOGIN_STATUS_UNAVAILABLE') from exc
    # The actual host must confirm the installed version's status format.
    text = (result.stdout + b'\n' + result.stderr).decode('utf-8', errors='replace')
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    require(result.returncode == 0 and lines == ['Logged in using ChatGPT'],
            'CODEX_CHATGPT_LOGIN_REQUIRED')


def command(binary: Path, model: str, schema: Path) -> list[str]:
    require(re.fullmatch(r'[A-Za-z0-9._-]{3,80}', model) is not None,
            'CODEX_MODEL_NOT_APPROVED')
    return [checked_binary(binary), '-a', 'never', 'exec',
            '--ignore-user-config', '--strict-config', '--ephemeral',
            '--sandbox', 'read-only', '--skip-git-repo-check', '--json',
            '-c', 'forced_login_method="chatgpt"',
            '-c', 'model_provider="openai"',
            '-c', 'web_search="disabled"',
            '-c', 'model_reasoning_effort="medium"',
            '-m', model, '--output-schema', str(schema), '-']


def validate_verdict(raw: str) -> dict:
    require(len(raw.encode('utf-8')) <= MAX_RESULT and
            not bridge.SENSITIVE_RE.search(raw), 'CODEX_RESULT_UNSAFE')
    try:
        obj = json.loads(raw)
    except ValueError as exc:
        raise Hold('CODEX_RESULT_JSON_INVALID') from exc
    expected = {'verdict', 'summary', 'next_action', 'limitations', 'findings'}
    require(isinstance(obj, dict) and set(obj) == expected and
            obj['verdict'] in bridge.DECISIONS and
            isinstance(obj['summary'], str) and isinstance(obj['next_action'], str) and
            isinstance(obj['limitations'], list) and
            all(isinstance(x, str) for x in obj['limitations']) and
            isinstance(obj['findings'], list), 'CODEX_RESULT_SCHEMA_INVALID')
    for f in obj['findings']:
        require(isinstance(f, dict) and
                set(f) == {'id', 'decision', 'summary', 'rationale', 'required_change'} and
                all(isinstance(v, str) for v in f.values()) and
                f['decision'] in bridge.DECISIONS, 'CODEX_FINDING_INVALID')
    return obj


def parse_events(raw: bytes) -> tuple[dict, dict]:
    """Accept a single completed text-only turn; no raw event publication.

    This is post-execution validation, NOT a sandbox. The host must enforce
    filesystem/credential isolation, no tool network, and a bounded process tree.
    """
    require(0 < len(raw) <= MAX_EVENTS, 'CODEX_EVENT_SIZE_INVALID')
    thread, usage, final = None, None, None
    starts, completed = 0, 0
    try:
        for line in raw.decode('utf-8').splitlines():
            if not line.strip():
                continue
            e = json.loads(line)
            require(isinstance(e, dict), 'CODEX_EVENT_INVALID')
            kind = e.get('type')
            if kind == 'thread.started':
                require(thread is None and isinstance(e.get('thread_id'), str) and
                        re.fullmatch(r'[A-Za-z0-9_-]{8,128}', e['thread_id']) is not None,
                        'CODEX_THREAD_INVALID')
                thread = e['thread_id']
            elif kind == 'turn.started':
                require(thread is not None and starts == 0 and completed == 0,
                        'CODEX_TURN_SEQUENCE_INVALID')
                starts += 1
            elif kind == 'turn.completed':
                require(starts == 1 and completed == 0, 'CODEX_TURN_SEQUENCE_INVALID')
                completed += 1
                u = e.get('usage')
                require(isinstance(u, dict), 'CODEX_USAGE_MISSING')
                keys = ('input_tokens', 'output_tokens', 'cached_input_tokens',
                        'reasoning_output_tokens')
                require(all(type(u.get(k)) is int and u[k] >= 0
                            for k in keys[:2]), 'CODEX_USAGE_INVALID')
                usage = {k: u[k] for k in keys if k in u}
                require(all(type(v) is int and v >= 0 for v in usage.values()),
                        'CODEX_USAGE_INVALID')
            elif kind in ('item.started', 'item.updated', 'item.completed'):
                require(starts == 1 and completed == 0, 'CODEX_TURN_SEQUENCE_INVALID')
                item = e.get('item')
                require(isinstance(item, dict) and
                        item.get('type') in ('reasoning', 'agent_message'),
                        'CODEX_TOOL_OR_UNKNOWN_ITEM_NO_PUBLISH')
                if kind == 'item.completed' and item['type'] == 'agent_message':
                    require(isinstance(item.get('text'), str), 'CODEX_MESSAGE_INVALID')
                    final = item['text']
            else:
                # Error, failed turn, extra event kinds: fail closed.
                raise Hold('CODEX_EVENT_UNEXPECTED_NO_RETRY')
    except (ValueError, UnicodeError) as exc:
        raise Hold('CODEX_EVENT_INVALID') from exc
    require(thread is not None and starts == completed == 1 and usage is not None and
            final is not None, 'CODEX_INCOMPLETE_NO_RETRY')
    return validate_verdict(final), {'backend': BACKEND, 'thread_id': thread,
                                    'usage': usage, 'actual_model': 'UNVERIFIED'}


def run_claimed(*, binary: Path, codex_home: Path, isolated_root: Path, model: str,
                prompt: str, claim: dict, rid: str, parent_env: dict,
                timeout_seconds: int = 180) -> tuple[dict, dict]:
    """One launch after trusted host verifies the remote reservation.

    Do not pass arbitrary claims or paths from GitHub here. Host integration
    must pin the actual bytes, execute under a dedicated protected OS identity
    and job object, and enforce zero extra-credit / no paid fallback policy.
    """
    require(bridge.RID_RE.fullmatch(rid) is not None and
            claim.get('request_id') == rid and claim.get('backend') == BACKEND and
            claim.get('claim_scope') == 'REQUEST_ID' and
            claim.get('state') == 'CLAIMED_CALL_MAY_OCCUR_NO_AUTO_RETRY' and
            claim.get('model') == model and
            claim.get('input_sha256') == hashlib.sha256(prompt.encode('utf-8')).hexdigest(),
            'CODEX_CLAIM_INPUT_MISMATCH')
    require(0 < len(prompt.encode('utf-8')) <= 140_000 and
            not bridge.SENSITIVE_RE.search(prompt), 'CODEX_INPUT_UNSAFE')
    require(isolated_root.is_absolute() and isolated_root.is_dir() and
            not isolated_root.is_symlink() and 1 <= timeout_seconds <= 600,
            'CODEX_ISOLATION_NOT_VERIFIED')
    env = child_env(parent_env, codex_home)
    # A fresh empty workdir, not the source checkout; no GitHub token in child env.
    with tempfile.TemporaryDirectory(prefix='cowork-codex-', dir=isolated_root) as td:
        cwd = Path(td)
        schema = cwd / 'schema.json'
        schema.write_text(json.dumps(bridge.response_schema()), encoding='utf-8')
        verify_login(binary, env, cwd)
        args = command(binary, model, schema)
        # The fixed instructions must not be supplied by untrusted review text.
        # The caller hashes the entire prompt, including these instructions.
        try:
            result = subprocess.run(args, input=prompt.encode('utf-8'), cwd=cwd,
                                    env=env, capture_output=True, shell=False,
                                    timeout=timeout_seconds, check=False)
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise Hold('CODEX_LAUNCH_UNCERTAIN_NO_RETRY') from exc
        require(result.returncode == 0, 'CODEX_EXIT_NONZERO_NO_RETRY')
        verdict, receipt = parse_events(result.stdout)
        return verdict, {**receipt, 'requested_model': model,
                         'input_sha256': claim['input_sha256']}
