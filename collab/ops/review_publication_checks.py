#!/usr/bin/env python3
"""Checks applied to a NEW review publication, before Commit A (contract r0013).

Called by review_request_gate.check_request_for_publication, so the Python submitter, the staged entry and any
API-side publisher that runs the same function judge identical bytes. Standard library and git only.
Passing grants no approval, signature, READY or model call. Frozen historical requests are not re-judged here.
"""
from __future__ import annotations

import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import tempfile
import zipfile

COWORK_REPO = "wonhwipark/CoWork-Skill-Collab"
# Other repositories a manifest may cite. A repository outside this map cannot be verified, so it blocks.
DEFAULT_REMOTES = {"wonhwipark/L1Work": "https://github.com/wonhwipark/L1Work.git"}

ARCH_BASENAME = "CoWork_L1_Integrated_Architecture_20261125_KST.html"
ARCH_PATH = "collab/projects/COWORK-SKILL-DISCOVERY-20261112-001/" + ARCH_BASENAME
ARCH_ENTRY = "evidence/" + ARCH_BASENAME

MANIFEST_NAME = "SOURCE_MANIFEST.json"
MANIFEST_SCHEMA = "REVIEW_SOURCE_MANIFEST_V1"
SOURCE_KEYS = {"repo", "path", "commit", "git_blob", "sha256", "bytes", "entry"}
SOURCE_OPTIONAL = {"revision"}
GENERATED_KEYS = {"entry", "role", "basis"}

RESERVED_ROOT = "__skill_collab_context__"
WINDOWS_DEVICES = re.compile(r"(?i)^(con|prn|aux|nul|com[0-9¹²³]|lpt[0-9¹²³]|conin\$|conout\$)(\..*|\s*)?$")
WINDOWS_BAD_CHARS = re.compile(r'[<>:"|?*\x00-\x1f]')
MAX_ENTRIES = 5000                       # same ceilings as the watcher's extraction guard
MAX_UNCOMPRESSED = 200 * 1024 * 1024

# knowledge_refs: observed use up to 2026-12-01 is 5 requests, at most 3 files, largest 56,865 bytes.
MAX_REFS = 8
MAX_REF_BYTES = 262_144
MAX_REFS_TOTAL = 524_288
REF_PREFIXES = ("/SKILL-COLLAB/knowledge/", "/SKILL-COLLAB/projects/")
MAX_SOURCE_BYTES = 32 * 1024 * 1024

HEX40 = re.compile(r"[0-9a-f]{40}\Z")
HEX64 = re.compile(r"[0-9a-f]{64}\Z")
AR_TOKEN = re.compile(r"\bAR(0[1-9]|10)\b")


class PublicationBlocked(ValueError):
    """Fail closed. The message is a stable reason code, optionally followed by ': detail'."""


def blocked(code: str, detail: str = "") -> PublicationBlocked:
    return PublicationBlocked(code + (": " + detail[:200] if detail else ""))


def git_blob_id(data: bytes) -> str:
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def safe_repo_path(value: object) -> str:
    if (not isinstance(value, str) or not value or "\\" in value or "\x00" in value or value.startswith("/")
            or any(part in ("", ".", "..") for part in value.split("/"))):
        raise blocked("SOURCE_PATH_UNSAFE", str(value))
    return value


class GitSources:
    """Read-only access to pinned git objects. CoWork objects come from the verified clone; other allowed
    repositories are fetched into a temporary bare clone. A commit must be an ancestor of that repository's main."""

    def __init__(self, root: Path, head: str, remotes: dict[str, str] | None = None, timeout: int = 120):
        if not HEX40.fullmatch(head):
            raise blocked("SOURCE_HEAD_INVALID")
        self.root, self.head, self.timeout = Path(root), head, timeout
        self.remotes = dict(DEFAULT_REMOTES if remotes is None else remotes)
        self._temp: tempfile.TemporaryDirectory | None = None
        self._clones: dict[str, Path] = {}

    def close(self) -> None:
        if self._temp is not None:
            try:
                self._temp.cleanup()
            except OSError:
                pass                     # read-only git objects on Windows: leave the temp folder to the OS
            self._temp = None

    def _git(self, cwd: Path, *args: str) -> bytes:
        env = dict(os.environ, GIT_TERMINAL_PROMPT="0")
        try:
            proc = subprocess.run(["git", "-C", str(cwd), *args], capture_output=True, timeout=self.timeout,
                                  check=False, env=env)
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise blocked("SOURCE_GIT_UNAVAILABLE") from exc
        if proc.returncode:
            raise blocked("SOURCE_OBJECT_UNAVAILABLE", " ".join(args[:3]))
        return proc.stdout

    def _repo(self, repo: str) -> tuple[Path, str]:
        if repo == COWORK_REPO:
            return self.root, self.head
        if repo not in self.remotes:
            raise blocked("SOURCE_REPO_NOT_ALLOWED", str(repo))
        if repo not in self._clones:
            if self._temp is None:
                self._temp = tempfile.TemporaryDirectory(prefix="cowork-sources-")
            target = Path(self._temp.name) / f"r{len(self._clones)}"
            self._git(Path(self._temp.name), "clone", "--quiet", "--bare", "--filter=blob:none",
                      "--single-branch", "--branch", "main", self.remotes[repo], str(target))
            self._clones[repo] = target
        return self._clones[repo], "refs/heads/main"

    def blob_id_at(self, repo: str, commit: str, path: str) -> str:
        cwd, _ = self._repo(repo)
        line = self._git(cwd, "ls-tree", "-z", "--full-tree", commit, "--",
                         ":(literal)" + safe_repo_path(path)).decode("utf-8", "replace")
        match = re.fullmatch(r"(100644|100755) blob ([0-9a-f]{40})\t([^\x00]+)\x00", line)
        if not match or match.group(3) != path:
            raise blocked("SOURCE_PATH_NOT_REGULAR_FILE", path)
        return match.group(2)

    def read(self, repo: str, commit: str, path: str) -> tuple[bytes, str]:
        if not isinstance(commit, str) or not HEX40.fullmatch(commit):
            raise blocked("SOURCE_COMMIT_INVALID", str(commit))
        cwd, tip = self._repo(repo)
        try:
            self._git(cwd, "merge-base", "--is-ancestor", commit, tip)
        except PublicationBlocked as exc:
            raise blocked("SOURCE_COMMIT_NOT_ON_MAIN", f"{repo} {commit}") from exc
        blob = self.blob_id_at(repo, commit, path)
        if int(self._git(cwd, "cat-file", "-s", blob).strip()) > MAX_SOURCE_BYTES:
            raise blocked("SOURCE_TOO_LARGE", path)
        data = self._git(cwd, "cat-file", "blob", blob)
        if git_blob_id(data) != blob:
            raise blocked("SOURCE_OBJECT_MISMATCH", path)
        return data, blob


# ---------------------------------------------------------------- front matter
def parse_front_matter_strict(text: str) -> dict:
    """The subset of YAML that REQUEST files use, with duplicate keys refused at every level. Anything the watcher's
    yaml.safe_load could read differently (anchors, flow mappings, comments in references) is refused."""
    if not text.startswith("---\n"):
        raise blocked("REQUEST_FRONTMATTER_MISSING")
    end = text.find("\n---\n", 4)
    if end < 0:
        raise blocked("REQUEST_FRONTMATTER_INVALID")
    block = text[4:end]
    if re.search("[\r\t\x0b\x0c\x85  ]", block):
        raise blocked("REQUEST_FRONTMATTER_CONTROL_CHARACTER")
    fields: dict = {}
    current: str | None = None
    for line in block.split("\n"):
        if not line.strip():
            continue
        top = re.fullmatch(r"([a-z][a-z0-9_]*):(?: (.*))?", line)
        if top:
            key, value = top.group(1), (top.group(2) or "").strip()
            if key in fields:
                raise blocked("REQUEST_DUPLICATE_FIELD", key)
            if value[:1] in ("{", "&", "*", "|", ">", "!") or value[:1] == "[" and "{" in value:
                raise blocked("REQUEST_FRONTMATTER_UNSUPPORTED", key)
            if key == "knowledge_refs":
                if value not in ("", "[]"):
                    raise blocked("KNOWLEDGE_REFS_FORM_UNSUPPORTED")
                fields[key] = []
                current = key if value == "" else None
            else:
                fields[key] = value if value else []
                current = None if value else key
            continue
        item = re.fullmatch(r"  - (.+)", line)
        cont = re.fullmatch(r"    ([a-z0-9_]+): (.+)", line)
        if current == "knowledge_refs":
            pair = re.fullmatch(r"([a-z0-9_]+): (.+)", item.group(1)) if item else None
            if pair:
                fields[current].append({})
                key, value = pair.group(1), pair.group(2)
            elif cont and fields[current]:
                key, value = cont.group(1), cont.group(2)
            else:
                raise blocked("KNOWLEDGE_REFS_FORM_UNSUPPORTED", line)
            if key not in ("path", "sha256"):
                raise blocked("KNOWLEDGE_REF_KEY_UNSUPPORTED", key)
            if key in fields[current][-1]:
                raise blocked("REQUEST_DUPLICATE_FIELD", "knowledge_refs." + key)
            value = value.strip()
            if " #" in value or value[:1] in ("{", "[", "&", "*", "|", ">", "!"):
                raise blocked("KNOWLEDGE_REFS_FORM_UNSUPPORTED", line)
            if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
                value = value[1:-1]
            fields[current][-1][key] = value
        elif current is not None and item and ": " not in item.group(1):
            fields[current].append(item.group(1).strip())
        else:
            raise blocked("REQUEST_FRONTMATTER_UNSUPPORTED", line)
    return fields


def architecture_context(body: str) -> str:
    lines = [line for line in body.split("\n") if line.startswith("Architecture-Context:")]
    if len(lines) != 1:
        raise blocked("ARCHITECTURE_CONTEXT_DECLARATION_REQUIRED", f"found {len(lines)} lines")
    value = lines[0][len("Architecture-Context:"):].strip()
    if value not in ("REQUIRED", "NOT_APPLICABLE"):
        raise blocked("ARCHITECTURE_CONTEXT_VALUE_INVALID", value)
    if value == "NOT_APPLICABLE":
        reasons = [line.split(":", 1)[1].strip() for line in body.split("\n")
                   if line.startswith("Architecture-Context-Reason:")]
        if len(reasons) != 1 or len(reasons[0]) < 5:
            raise blocked("ARCHITECTURE_CONTEXT_REASON_REQUIRED")
    return value


# ---------------------------------------------------------------- package
def check_zip_names(infos: list[zipfile.ZipInfo]) -> None:
    """Refuse anything that Windows extraction would merge, rename or place in the watcher's reserved folder."""
    if len(infos) > MAX_ENTRIES:
        raise blocked("PACKAGE_TOO_MANY_ENTRIES")
    if sum(i.file_size for i in infos) > MAX_UNCOMPRESSED:
        raise blocked("PACKAGE_UNCOMPRESSED_TOO_LARGE")
    files: dict[str, str] = {}
    folders: dict[str, str] = {}
    for info in infos:
        name = info.filename
        is_dir = name.endswith("/")
        parts = name.rstrip("/").split("/")
        if not name or name.startswith("/") or "\\" in name or any(p in ("", ".", "..") for p in parts):
            raise blocked("PACKAGE_NAME_UNSAFE", name)
        if getattr(info, "orig_filename", name) != name:
            raise blocked("PACKAGE_NAME_TRUNCATED", name)
        for part in parts:
            if part.endswith((".", " ")) or WINDOWS_BAD_CHARS.search(part) or WINDOWS_DEVICES.match(part):
                raise blocked("PACKAGE_NAME_NOT_WINDOWS_SAFE", name)
        if parts[0].casefold() == RESERVED_ROOT:
            raise blocked("PACKAGE_RESERVED_FOLDER", name)
        for depth in range(1, len(parts) + (1 if is_dir else 0)):
            prefix = "/".join(parts[:depth])
            if folders.setdefault(prefix.casefold(), prefix) != prefix:
                raise blocked("PACKAGE_NAME_CASE_COLLISION", prefix)
        if not is_dir:
            key = "/".join(parts).casefold()
            if key in files:
                raise blocked("PACKAGE_NAME_CASE_COLLISION" if files[key] != name else "PACKAGE_NAME_DUPLICATE", name)
            files[key] = name
    for key in files:
        if key in folders:
            raise blocked("PACKAGE_FILE_FOLDER_CONFLICT", files[key])


def check_extraction(archive: zipfile.ZipFile) -> dict[str, bytes]:
    """Extract on this platform and compare every file with its entry. Returns {entry name: bytes}."""
    contents: dict[str, bytes] = {}
    try:
        with tempfile.TemporaryDirectory(prefix="cowork-extract-") as tmp:
            base = Path(tmp)
            for info in archive.infolist():
                if info.is_dir():
                    continue
                data = archive.read(info)
                written = Path(archive.extract(info, base))
                if written != base.joinpath(*PurePosixPath(info.filename).parts) or written.read_bytes() != data:
                    raise blocked("PACKAGE_EXTRACTION_MISMATCH", info.filename)
                contents[info.filename] = data
            if sum(1 for p in base.rglob("*") if p.is_file()) != len(contents):
                raise blocked("PACKAGE_EXTRACTION_COUNT_MISMATCH")
    except (zipfile.BadZipFile, RuntimeError, OSError, NotImplementedError) as exc:
        raise blocked("PACKAGE_EXTRACTION_FAILED", type(exc).__name__) from exc
    return contents


def _no_duplicates(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise blocked("SOURCE_MANIFEST_DUPLICATE_KEY", key)
        out[key] = value
    return out


def _load_manifest(raw: bytes):
    try:
        return json.loads(raw.decode("utf-8"), object_pairs_hook=_no_duplicates)
    except PublicationBlocked:
        raise
    except (UnicodeDecodeError, ValueError) as exc:
        raise blocked("SOURCE_MANIFEST_UNREADABLE") from exc


def verify_manifest(manifest: object, contents: dict[str, bytes], sources: GitSources) -> list[dict]:
    if not isinstance(manifest, dict) or manifest.get("schema") != MANIFEST_SCHEMA or \
            not set(manifest) <= {"schema", "sources", "generated"}:
        raise blocked("SOURCE_MANIFEST_SCHEMA")
    rows, generated = manifest.get("sources"), manifest.get("generated", [])
    if not isinstance(rows, list) or not rows or not isinstance(generated, list):
        raise blocked("SOURCE_MANIFEST_SCHEMA")
    covered: set[str] = {MANIFEST_NAME}
    evidence: list[dict] = []

    def claim(entry: object) -> str:
        if not isinstance(entry, str) or entry not in contents:
            raise blocked("SOURCE_MANIFEST_ENTRY_MISSING", str(entry))
        if entry in covered:
            raise blocked("SOURCE_MANIFEST_ENTRY_DUPLICATE", entry)
        covered.add(entry)
        return entry

    for row in generated:
        if not isinstance(row, dict) or set(row) != GENERATED_KEYS or \
                not all(isinstance(row[k], str) and len(row[k].strip()) >= 3 for k in ("role", "basis")):
            raise blocked("SOURCE_MANIFEST_GENERATED_ROW")
        entry = claim(row["entry"])
        if PurePosixPath(entry).name.casefold() == ARCH_BASENAME.casefold():
            raise blocked("ARCHITECTURE_MUST_BE_PINNED_SOURCE", entry)
    for row in rows:
        if not isinstance(row, dict) or not SOURCE_KEYS <= set(row) <= SOURCE_KEYS | SOURCE_OPTIONAL:
            raise blocked("SOURCE_MANIFEST_SOURCE_ROW")
        entry = claim(row["entry"])
        data = contents[entry]
        if type(row["bytes"]) is not int or row["bytes"] != len(data):
            raise blocked("SOURCE_BYTES_MISMATCH", entry)
        if row["sha256"] != hashlib.sha256(data).hexdigest():
            raise blocked("SOURCE_SHA256_MISMATCH", entry)
        if row["git_blob"] != git_blob_id(data):
            raise blocked("SOURCE_BLOB_MISMATCH", entry)
        original, blob = sources.read(row["repo"], row["commit"], row["path"])
        if original != data or blob != row["git_blob"]:
            raise blocked("SOURCE_ORIGINAL_MISMATCH", entry)
        evidence.append({k: row[k] for k in ("entry", "repo", "path", "commit", "git_blob", "sha256", "bytes")})
    unknown = sorted(set(contents) - covered)
    if unknown:
        raise blocked("PACKAGE_ENTRY_UNCLASSIFIED", ", ".join(unknown))
    return evidence


def check_architecture(manifest: dict, body: str, sources: GitSources) -> None:
    rows = [r for r in manifest["sources"] if r["path"] == ARCH_PATH and r["repo"] == COWORK_REPO]
    if len(rows) != 1 or rows[0]["entry"] != ARCH_ENTRY:
        raise blocked("ARCHITECTURE_SOURCE_REQUIRED")
    row = rows[0]
    for other in manifest["sources"]:
        if other is not row and PurePosixPath(other["entry"]).name.casefold() == ARCH_BASENAME.casefold():
            raise blocked("ARCHITECTURE_MIRROR_NOT_ALLOWED", other["path"])
    if sources.blob_id_at(COWORK_REPO, sources.head, ARCH_PATH) != row["git_blob"]:
        raise blocked("ARCHITECTURE_SOURCE_STALE", "the canonical file at the submission head differs")
    revision = row.get("revision")
    if not isinstance(revision, str) or not revision.strip():
        raise blocked("ARCHITECTURE_REVISION_REQUIRED")
    wanted = {"revision": revision, "commit": row["commit"], "blob": row["git_blob"], "sha256": row["sha256"],
              "bytes": str(row["bytes"]), "entry": ARCH_ENTRY}
    missing = [name for name, value in wanted.items() if value not in body]
    if missing:
        raise blocked("ARCHITECTURE_MEMO_INCOMPLETE", ", ".join(missing))
    if not AR_TOKEN.search(body):
        raise blocked("ARCHITECTURE_MEMO_INCOMPLETE", "AR identifiers")


def check_knowledge_refs(refs: list, sources: GitSources | None) -> int:
    if not refs:
        return 0
    if len(refs) > MAX_REFS:
        raise blocked("KNOWLEDGE_REFS_TOO_MANY", str(len(refs)))
    if sources is None:
        raise blocked("SOURCE_VERIFICATION_REQUIRED", "knowledge_refs")
    seen: set[str] = set()
    total = 0
    for ref in refs:
        path, sha = ref.get("path", ""), ref.get("sha256", "")
        if not path.startswith(REF_PREFIXES) or "\\" in path or \
                any(p in ("", ".", "..") for p in path.split("/")[1:]):
            raise blocked("KNOWLEDGE_REF_PATH_NOT_ALLOWED", path)
        if path.casefold() in seen:
            raise blocked("KNOWLEDGE_REF_DUPLICATE", path)
        seen.add(path.casefold())
        if not HEX64.fullmatch(sha):
            raise blocked("KNOWLEDGE_REF_SHA256_INVALID", path)
        data, _ = sources.read(COWORK_REPO, sources.head, "collab/" + path[len("/SKILL-COLLAB/"):])
        if hashlib.sha256(data).hexdigest() != sha:
            raise blocked("KNOWLEDGE_REF_SHA256_MISMATCH", path)
        total += len(data)
        if len(data) > MAX_REF_BYTES or total > MAX_REFS_TOTAL:
            raise blocked("KNOWLEDGE_REFS_TOO_LARGE", path)
    return len(refs)


def check_publication(request_bytes: bytes, package_bytes: bytes, sources: GitSources | None) -> dict:
    """All new-publication checks over one exact REQUEST and ZIP. Raises PublicationBlocked; never returns a
    partial or NOT_RUN pass: when originals are needed and cannot be read, publication is blocked."""
    try:
        text = request_bytes.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise blocked("REQUEST_NOT_UTF8") from exc
    fields = parse_front_matter_strict(text)
    body = text[text.find("\n---\n", 4) + 5:]
    context = architecture_context(body)
    try:
        with zipfile.ZipFile(io.BytesIO(package_bytes)) as archive:
            check_zip_names(archive.infolist())
            contents = check_extraction(archive)
    except zipfile.BadZipFile as exc:
        raise blocked("INVALID_PACKAGE_ZIP") from exc
    manifest = None
    if MANIFEST_NAME in contents:
        try:
            candidate = _load_manifest(contents[MANIFEST_NAME])
        except PublicationBlocked:
            if context == "REQUIRED":
                raise
            candidate = None             # an unrelated package may carry its own file of this name
        schema = str(candidate.get("schema", "")) if isinstance(candidate, dict) else ""
        if context == "REQUIRED" or schema.startswith("REVIEW_SOURCE_MANIFEST"):
            manifest = candidate
    if context == "REQUIRED" and manifest is None:
        raise blocked("SOURCE_MANIFEST_REQUIRED")
    if context == "NOT_APPLICABLE":
        extra = [n for n in contents if PurePosixPath(n).name.casefold() == ARCH_BASENAME.casefold()]
        if extra:
            raise blocked("ARCHITECTURE_HTML_NOT_APPLICABLE", extra[0])
    evidence: list[dict] = []
    if manifest is not None:
        if sources is None:
            raise blocked("SOURCE_VERIFICATION_REQUIRED", MANIFEST_NAME)
        evidence = verify_manifest(manifest, contents, sources)
        if context == "REQUIRED":
            check_architecture(manifest, body, sources)
    refs = check_knowledge_refs(fields.get("knowledge_refs") or [], sources)
    return {"status": "PASS", "architecture_context": context,
            "zip_names": "PASS", "extraction": "PASS", "files": len(contents),
            "manifest": "VERIFIED" if manifest is not None else "NOT_REQUIRED",
            "sources": evidence, "knowledge_refs_verified": refs,
            "verified_head": sources.head if sources is not None else None}
