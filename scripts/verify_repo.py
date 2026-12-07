#!/usr/bin/env python3
"""Zero-dependency repository verification script for gefei-agent.

Checks:
1. JSON validity & schema/file/SHA-256 consistency of BUILD_MANIFEST.json and
   capability-destinations.json (plus capability-index.md coverage).
2. Valid YAML frontmatter across gefei/SKILL.md and all gefei-*/SKILL.md files.
3. Zero broken internal Markdown links (paths and #heading anchors) and routing
   table references.
4. Zero local absolute path leaks (macOS/Linux/Windows home dirs, file-scheme URIs).
5. LICENSE presence/integrity (CC BY-NC 4.0) and article-count consistency.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path
from urllib.parse import unquote

HEX64_RE = re.compile(r"^[0-9a-f]{64}$")
MD_LINK_RE = re.compile(r"!?\[(?:[^\[\]]|\[[^\]]*\])*\]\(([^)]+)\)")
INLINE_CODE_RE = re.compile(r"`[^`]*`")
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
REF_PATH_RE = re.compile(r"\b(references/[A-Za-z0-9_.\-/]+\.md)\b")

# Construct local-path leak patterns without embedding literal forbidden prefixes.
LOCAL_PATH_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("macOS user path", re.compile("/" + "Users/")),
    ("Linux home path", re.compile("/" + "home/[^\\s\"')>]+")),
    ("Windows user path", re.compile(r"[A-Za-z]:\\" + "Users" + r"\\")),
    ("file-scheme URI", re.compile("file" + "://")),
]


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def parse_frontmatter(text: str, rel: str) -> tuple[dict[str, object] | None, str, list[str]]:
    """Zero-dependency parser for SKILL.md YAML frontmatter."""
    errors: list[str] = []
    normalized = text.replace("\r\n", "\n")
    if not normalized.startswith("---\n"):
        return None, normalized, [f"{rel}: missing opening '---' YAML frontmatter delimiter"]

    end_match = re.search(r"\n---\n", normalized[4:])
    if not end_match:
        return None, normalized, [f"{rel}: missing closing '---' YAML frontmatter delimiter"]

    fm_text = normalized[4 : 4 + end_match.start()]
    body = normalized[4 + end_match.end() :]
    lines = fm_text.split("\n")

    data: dict[str, object] = {}
    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            i += 1
            continue
        if line[0].isspace():
            errors.append(f"{rel}: unexpected indentation at frontmatter line {i + 2}: {line!r}")
            i += 1
            continue
        if ":" not in line:
            errors.append(f"{rel}: invalid YAML mapping line {i + 2}: {line!r}")
            i += 1
            continue

        key, raw_val = line.split(":", 1)
        key = key.strip()
        val = raw_val.strip()
        if not key:
            errors.append(f"{rel}: empty YAML key at frontmatter line {i + 2}")
            i += 1
            continue
        if key in data:
            errors.append(f"{rel}: duplicate YAML key {key!r} at frontmatter line {i + 2}")

        if val in ("|", "|-", "|+", ">", ">-", ">+"):
            block_lines: list[str] = []
            i += 1
            base_indent: int | None = None
            while i < len(lines):
                bline = lines[i]
                if not bline.strip():
                    block_lines.append("")
                    i += 1
                    continue
                indent = len(bline) - len(bline.lstrip(" "))
                if indent == 0:
                    break
                if base_indent is None:
                    base_indent = indent
                block_lines.append(bline[min(indent, base_indent) :])
                i += 1
            if val.startswith(">"):
                data[key] = " ".join(part.strip() for part in block_lines if part.strip())
            else:
                data[key] = "\n".join(block_lines).strip()
            continue

        if val == "":
            # Expect a nested mapping (e.g. metadata:)
            nested: dict[str, str] = {}
            i += 1
            while i < len(lines):
                nline = lines[i]
                if not nline.strip() or nline.strip().startswith("#"):
                    i += 1
                    continue
                if not nline[0].isspace():
                    break
                if ":" not in nline:
                    errors.append(f"{rel}: invalid nested YAML line {i + 2}: {nline!r}")
                    i += 1
                    continue
                nkey, nval = nline.strip().split(":", 1)
                nkey = nkey.strip()
                nval = nval.strip()
                if len(nval) >= 2 and nval[0] == nval[-1] and nval[0] in ("'", '"'):
                    nval = nval[1:-1]
                if nkey in nested:
                    errors.append(f"{rel}: duplicate nested key {key}.{nkey} at line {i + 2}")
                nested[nkey] = nval
                i += 1
            data[key] = nested
            continue

        if len(val) >= 2 and val[0] == val[-1] and val[0] in ("'", '"'):
            val = val[1:-1]
        data[key] = val
        i += 1

    return data, body, errors


def github_heading_slug(heading_text: str) -> str:
    """Approximate GitHub Flavored Markdown anchor slug generation."""
    cleaned = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", heading_text)
    cleaned = re.sub(r"[`*_~]", "", cleaned).strip().lower()
    out: list[str] = []
    for ch in cleaned:
        if ch == " ":
            out.append("-")
        elif ch in ("-", "_"):
            out.append(ch)
        else:
            cat = unicodedata.category(ch)
            if cat[0] in ("L", "N", "M"):
                out.append(ch)
    return "".join(out)


def collect_markdown_anchors(path: Path) -> set[str]:
    anchors: set[str] = set()
    counts: dict[str, int] = {}
    in_fence = False
    fence_char = ""
    fence_len = 0

    for line in path.read_text(encoding="utf-8").splitlines():
        fm = FENCE_RE.match(line)
        if fm:
            marker = fm.group(1)
            if not in_fence:
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_len:
                in_fence = False
            continue
        if in_fence:
            continue
        hm = HEADING_RE.match(line)
        if not hm:
            continue
        slug = github_heading_slug(hm.group(2))
        if not slug:
            continue
        seen = counts.get(slug, 0)
        counts[slug] = seen + 1
        anchors.add(slug if seen == 0 else f"{slug}-{seen}")
    return anchors


def check_json_and_manifests(root: Path) -> tuple[dict | None, dict | None, list[str], list[str]]:
    errors: list[str] = []
    info: list[str] = []

    manifest_path = root / "BUILD_MANIFEST.json"
    dest_path = root / "capability-destinations.json"
    manifest = None
    dest = None

    for label, path in [("BUILD_MANIFEST.json", manifest_path), ("capability-destinations.json", dest_path)]:
        if not path.is_file():
            errors.append(f"Missing required JSON file: {label}")
            continue
        try:
            parsed = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{label}: invalid JSON ({exc})")
            continue
        if not isinstance(parsed, dict):
            errors.append(f"{label}: top-level JSON value must be an object")
            continue
        if label == "BUILD_MANIFEST.json":
            manifest = parsed
        else:
            dest = parsed

    if manifest is None or dest is None:
        return manifest, dest, errors, info

    router_ep = dest.get("router_entrypoint")
    destinations = dest.get("destinations")
    if not isinstance(router_ep, str) or not router_ep:
        errors.append("capability-destinations.json: missing or invalid 'router_entrypoint'")
        return manifest, dest, errors, info
    if not isinstance(destinations, dict) or not destinations:
        errors.append("capability-destinations.json: missing or empty 'destinations'")
        return manifest, dest, errors, info

    if dest.get("capability_count") != len(destinations):
        errors.append(
            f"capability-destinations.json: capability_count={dest.get('capability_count')} "
            f"!= len(destinations)={len(destinations)}"
        )

    expected_entrypoints: set[str] = {router_ep}
    expected_cards: set[str] = set()
    required_hashed_files: set[str] = {
        "capability-destinations.json",
        f"{router_ep}/SKILL.md",
    }
    promoted_count = 0

    for cap_id, entry in destinations.items():
        if not isinstance(entry, dict):
            errors.append(f"capability-destinations.json: {cap_id} must be an object")
            continue
        if "promoted_to" in entry:
            promoted_count += 1
            skill_dir = entry["promoted_to"]
            router_view = entry.get("router_view")
            if not isinstance(skill_dir, str) or not skill_dir:
                errors.append(f"capability-destinations.json: {cap_id} invalid 'promoted_to'")
            else:
                expected_entrypoints.add(skill_dir)
                skill_file = f"{skill_dir}/SKILL.md"
                required_hashed_files.add(skill_file)
                if not (root / skill_file).is_file():
                    errors.append(f"capability-destinations.json: missing promoted skill file {skill_file}")
            if not isinstance(router_view, str) or not router_view:
                errors.append(f"capability-destinations.json: {cap_id} missing 'router_view'")
            else:
                expected_cards.add(router_view)
                required_hashed_files.add(router_view)
                if not (root / router_view).is_file():
                    errors.append(f"capability-destinations.json: missing router_view file {router_view}")
        elif "served_by" in entry:
            if entry["served_by"] != router_ep:
                errors.append(
                    f"capability-destinations.json: {cap_id} served_by={entry['served_by']!r} != {router_ep!r}"
                )
            card = entry.get("card")
            if not isinstance(card, str) or not card:
                errors.append(f"capability-destinations.json: {cap_id} missing 'card'")
            else:
                expected_cards.add(card)
                required_hashed_files.add(card)
                if not (root / card).is_file():
                    errors.append(f"capability-destinations.json: missing card file {card}")
        else:
            errors.append(f"capability-destinations.json: {cap_id} must specify 'promoted_to' or 'served_by'")

    if dest.get("entrypoint_count") != len(expected_entrypoints):
        errors.append(
            f"capability-destinations.json: entrypoint_count={dest.get('entrypoint_count')} "
            f"!= actual {len(expected_entrypoints)}"
        )

    actual_entrypoints = {p.parent.name for p in root.glob("gefei*/SKILL.md")}
    if actual_entrypoints != expected_entrypoints:
        extra = sorted(actual_entrypoints - expected_entrypoints)
        missing = sorted(expected_entrypoints - actual_entrypoints)
        if extra:
            errors.append(f"Unregistered skill directories not in capability-destinations.json: {extra}")
        if missing:
            errors.append(f"Skill directories missing on disk: {missing}")

    actual_cards = {
        p.relative_to(root).as_posix()
        for p in (root / router_ep / "references" / "capabilities").glob("*.md")
    }
    if actual_cards != expected_cards:
        extra = sorted(actual_cards - expected_cards)
        missing = sorted(expected_cards - actual_cards)
        if extra:
            errors.append(f"Capability cards on disk not registered in capability-destinations.json: {extra}")
        if missing:
            errors.append(f"Capability cards missing on disk: {missing}")

    # Cross-check capability-index.md
    cap_index_path = root / router_ep / "references" / "capability-index.md"
    if cap_index_path.is_file():
        indexed_caps: dict[str, str] = {}
        for line in cap_index_path.read_text(encoding="utf-8").splitlines():
            if line.startswith("| cap."):
                cols = [c.strip() for c in line.strip().strip("|").split("|")]
                if len(cols) >= 6:
                    indexed_caps[cols[0]] = cols[5]
        for cap_id, entry in destinations.items():
            if cap_id not in indexed_caps:
                errors.append(f"gefei/references/capability-index.md: missing capability_id {cap_id}")
                continue
            rel_card = indexed_caps[cap_id]
            expected_path = entry.get("router_view") or entry.get("card")
            full_card = f"{router_ep}/references/{rel_card}"
            if full_card != expected_path:
                errors.append(
                    f"gefei/references/capability-index.md: {cap_id} points to {full_card}, expected {expected_path}"
                )
            if not (root / full_card).is_file():
                errors.append(f"gefei/references/capability-index.md: target file does not exist: {full_card}")
        extra_indexed = sorted(set(indexed_caps) - set(destinations))
        if extra_indexed:
            errors.append(f"gefei/references/capability-index.md: unknown capability_ids: {extra_indexed}")
    else:
        errors.append("Missing gefei/references/capability-index.md")

    # Cross-check BUILD_MANIFEST.json
    if manifest.get("bundle_id") != dest.get("bundle_id"):
        errors.append(
            f"BUILD_MANIFEST.json: bundle_id={manifest.get('bundle_id')!r} "
            f"!= capability-destinations.json bundle_id={dest.get('bundle_id')!r}"
        )

    decision = manifest.get("decision")
    if isinstance(decision, dict):
        if decision.get("capability_count") != len(destinations):
            errors.append(
                f"BUILD_MANIFEST.json: decision.capability_count={decision.get('capability_count')} "
                f"!= {len(destinations)}"
            )
        if decision.get("promoted_count") != promoted_count:
            errors.append(
                f"BUILD_MANIFEST.json: decision.promoted_count={decision.get('promoted_count')} "
                f"!= {promoted_count}"
            )
    else:
        errors.append("BUILD_MANIFEST.json: missing or invalid 'decision' object")

    published_hashes = manifest.get("published_hashes")
    if not isinstance(published_hashes, dict) or not published_hashes:
        errors.append("BUILD_MANIFEST.json: missing or empty 'published_hashes'")
    else:
        missing_in_manifest = sorted(required_hashed_files - set(published_hashes.keys()))
        for rel in missing_in_manifest:
            errors.append(f"BUILD_MANIFEST.json: published_hashes missing core file {rel}")

        verified_hashes = 0
        for rel, expected_hash in published_hashes.items():
            if not isinstance(expected_hash, str) or not HEX64_RE.match(expected_hash):
                errors.append(f"BUILD_MANIFEST.json: invalid sha256 format for {rel}: {expected_hash!r}")
                continue
            target = root / rel
            if not target.is_file():
                errors.append(f"BUILD_MANIFEST.json: published_hashes references missing file {rel}")
                continue
            actual_hash = sha256_file(target)
            if actual_hash != expected_hash:
                errors.append(
                    f"BUILD_MANIFEST.json: sha256 mismatch for {rel} "
                    f"(manifest={expected_hash[:12]}..., actual={actual_hash[:12]}...)"
                )
            else:
                verified_hashes += 1
        info.append(
            f"Manifests OK: {len(destinations)} capabilities, {len(expected_entrypoints)} entrypoints, "
            f"{verified_hashes}/{len(published_hashes)} SHA-256 hashes verified"
        )

    return manifest, dest, errors, info


def check_skill_frontmatter(root: Path, dest: dict | None) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    skill_files = sorted(root.glob("gefei*/SKILL.md"))
    if not skill_files:
        return ["No gefei*/SKILL.md files found"], []

    router_ep = dest.get("router_entrypoint", "gefei") if dest else "gefei"
    bundle_id = dest.get("bundle_id") if dest else None
    promoted_map: dict[str, str] = {}
    if dest and isinstance(dest.get("destinations"), dict):
        for cap_id, entry in dest["destinations"].items():
            if isinstance(entry, dict) and isinstance(entry.get("promoted_to"), str):
                promoted_map[entry["promoted_to"]] = cap_id

    for path in skill_files:
        rel = path.relative_to(root).as_posix()
        dir_name = path.parent.name
        text = path.read_text(encoding="utf-8")
        fm, body, fm_errors = parse_frontmatter(text, rel)
        errors.extend(fm_errors)
        if fm is None:
            continue

        name = fm.get("name")
        desc = fm.get("description")
        meta = fm.get("metadata")

        if name != dir_name:
            errors.append(f"{rel}: frontmatter name={name!r} does not match directory name {dir_name!r}")
        if not isinstance(desc, str) or not desc.strip():
            errors.append(f"{rel}: missing or empty frontmatter 'description'")
        if not body.strip():
            errors.append(f"{rel}: empty Markdown body after frontmatter")

        if not isinstance(meta, dict) or not meta:
            errors.append(f"{rel}: missing or invalid frontmatter 'metadata' mapping")
            continue

        if bundle_id and meta.get("cangjie.bundle-id") != bundle_id:
            errors.append(
                f"{rel}: metadata cangjie.bundle-id={meta.get('cangjie.bundle-id')!r} != {bundle_id!r}"
            )
        if not meta.get("cangjie.generated-by"):
            errors.append(f"{rel}: missing metadata 'cangjie.generated-by'")

        if dir_name == router_ep:
            if meta.get("cangjie.variant") != "router":
                errors.append(f"{rel}: router skill must have cangjie.variant='router'")
            if dest:
                if meta.get("cangjie.capability-count") != str(dest.get("capability_count")):
                    errors.append(
                        f"{rel}: cangjie.capability-count={meta.get('cangjie.capability-count')!r} "
                        f"!= {dest.get('capability_count')!r}"
                    )
                if meta.get("cangjie.entrypoint-count") != str(dest.get("entrypoint_count")):
                    errors.append(
                        f"{rel}: cangjie.entrypoint-count={meta.get('cangjie.entrypoint-count')!r} "
                        f"!= {dest.get('entrypoint_count')!r}"
                    )
        else:
            expected_cap = promoted_map.get(dir_name)
            actual_cap = meta.get("cangjie.capability-id")
            if not actual_cap:
                errors.append(f"{rel}: missing metadata 'cangjie.capability-id'")
            elif expected_cap and actual_cap != expected_cap:
                errors.append(
                    f"{rel}: cangjie.capability-id={actual_cap!r} != {expected_cap!r} in capability-destinations.json"
                )
            if not meta.get("cangjie.source-title"):
                errors.append(f"{rel}: missing metadata 'cangjie.source-title'")

    return errors, [f"Skill frontmatter OK: {len(skill_files)} SKILL.md files validated"]


def check_markdown_links(root: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    root_resolved = root.resolve()
    md_files = sorted(p for p in root.rglob("*.md") if ".git" not in p.parts)
    anchors_cache: dict[Path, set[str]] = {}
    checked_links = 0

    def get_anchors(path: Path) -> set[str]:
        if path not in anchors_cache:
            anchors_cache[path] = collect_markdown_anchors(path)
        return anchors_cache[path]

    for md_path in md_files:
        rel = md_path.relative_to(root).as_posix()
        in_fence = False
        fence_char = ""
        fence_len = 0

        for lineno, line in enumerate(md_path.read_text(encoding="utf-8").splitlines(), 1):
            fm = FENCE_RE.match(line)
            if fm:
                marker = fm.group(1)
                if not in_fence:
                    in_fence = True
                    fence_char = marker[0]
                    fence_len = len(marker)
                elif marker[0] == fence_char and len(marker) >= fence_len:
                    in_fence = False
                continue
            if in_fence:
                continue

            scrubbed = INLINE_CODE_RE.sub("", line)
            for match in MD_LINK_RE.finditer(scrubbed):
                raw_target = match.group(1).strip()
                if not raw_target:
                    errors.append(f"{rel}:{lineno}: empty Markdown link target")
                    continue
                if raw_target.startswith("<") and ">" in raw_target:
                    target = raw_target[1 : raw_target.index(">")].strip()
                else:
                    target = raw_target.split()[0]

                if target.startswith(("http://", "https://", "mailto:", "tel:")):
                    continue

                checked_links += 1
                if target.startswith("#"):
                    frag = unquote(target[1:])
                    if frag not in get_anchors(md_path):
                        errors.append(f"{rel}:{lineno}: broken self-anchor #{frag}")
                    continue

                path_part, _, frag = target.partition("#")
                decoded_path = unquote(path_part)
                resolved = (md_path.parent / decoded_path).resolve()
                try:
                    resolved.relative_to(root_resolved)
                except ValueError:
                    errors.append(f"{rel}:{lineno}: link escapes repository root: {target}")
                    continue

                if not resolved.exists():
                    errors.append(f"{rel}:{lineno}: broken internal link {target!r}")
                    continue

                if frag and resolved.is_file() and resolved.suffix.lower() == ".md":
                    frag_dec = unquote(frag)
                    if frag_dec not in get_anchors(resolved):
                        errors.append(f"{rel}:{lineno}: broken anchor #{frag_dec} in {path_part}")

        # Also validate bare references/... paths inside gefei/SKILL.md
        if rel == "gefei/SKILL.md":
            for lineno, line in enumerate(md_path.read_text(encoding="utf-8").splitlines(), 1):
                for m in REF_PATH_RE.finditer(line):
                    ref_target = root / "gefei" / m.group(1)
                    checked_links += 1
                    if not ref_target.is_file():
                        errors.append(f"{rel}:{lineno}: broken reference path {m.group(1)!r}")

    return errors, [f"Internal Markdown links OK: {checked_links} internal links/references checked across {len(md_files)} files"]


def check_local_path_leaks(root: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    scanned = 0

    for path in sorted(root.rglob("*")):
        if ".git" in path.parts or not path.is_file():
            continue
        raw = path.read_bytes()
        if b"\x00" in raw:
            continue
        scanned += 1
        rel = path.relative_to(root).as_posix()
        text = raw.decode("utf-8", errors="replace")
        for lineno, line in enumerate(text.splitlines(), 1):
            for label, pattern in LOCAL_PATH_PATTERNS:
                if pattern.search(line):
                    errors.append(f"{rel}:{lineno}: local path leak ({label}): {line.strip()[:120]}")

    return errors, [f"Local path leak scan OK: 0 leaks across {scanned} text files"]


def check_license_and_sources(root: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    notes: list[str] = []

    for required in ("README.md", "SOURCES.md", "CHANGELOG.md", "LICENSE"):
        p = root / required
        if not p.is_file() or not p.read_text(encoding="utf-8").strip():
            errors.append(f"Missing or empty required top-level file: {required}")

    license_path = root / "LICENSE"
    if license_path.is_file():
        lic_text = license_path.read_text(encoding="utf-8")
        if "Attribution-NonCommercial 4.0 International" not in lic_text:
            errors.append("LICENSE: expected Creative Commons Attribution-NonCommercial 4.0 International text")

    index_path = root / "sources" / "articles-index.md"
    if not index_path.is_file():
        errors.append("Missing sources/articles-index.md")
    else:
        index_text = index_path.read_text(encoding="utf-8")
        row_count = sum(1 for line in index_text.splitlines() if re.match(r"^\|\s*\d{4}-\d{2}-\d{2}\s*\|", line))
        header_match = re.search(r"共\s*(\d+)\s*篇", index_text[:400])
        if not header_match:
            errors.append("sources/articles-index.md: missing declared article count ('共 N 篇') in header")
        else:
            declared = int(header_match.group(1))
            if declared != row_count:
                errors.append(
                    f"sources/articles-index.md: header declares {declared} articles, but table has {row_count} rows"
                )
            # Check consistency across core docs and skill files
            expected_count_str = f"{row_count}"
            count_files = [
                root / "README.md",
                root / "SOURCES.md",
                root / "gefei" / "SKILL.md",
                root / "gefei" / "references" / "overview.md",
                root / "gefei" / "references" / "cheatsheet.md",
                *sorted(root.glob("gefei-*/SKILL.md")),
            ]
            for cf in count_files:
                if not cf.is_file():
                    continue
                ctext = cf.read_text(encoding="utf-8")
                if f"{expected_count_str}篇" not in ctext and f"{expected_count_str} 篇" not in ctext:
                    errors.append(
                        f"{cf.relative_to(root).as_posix()}: article count does not match sources/articles-index.md ({row_count})"
                    )
            notes.append(f"License & sources OK: CC BY-NC 4.0 intact, {row_count} indexed articles consistent across docs/skills")

    return errors, notes


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify gefei-agent repository integrity.")
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Repository root directory (defaults to parent of scripts/).",
    )
    args = parser.parse_args()
    root = args.root.resolve()

    all_errors: list[str] = []

    _, dest, errs, notes = check_json_and_manifests(root)
    results: list[tuple[str, list[str], list[str]]] = [
        ("Manifests & JSON", errs, notes),
        ("Skill frontmatter", *check_skill_frontmatter(root, dest)),
        ("Internal Markdown links", *check_markdown_links(root)),
        ("Local path leak scan", *check_local_path_leaks(root)),
        ("License & sources", *check_license_and_sources(root)),
    ]

    for label, errs, notes in results:
        all_errors.extend(errs)
        if not errs:
            for note in notes:
                print(f"[PASS] {note}")
        else:
            print(f"[FAIL] {label}: {len(errs)} error(s)", file=sys.stderr)

    if all_errors:
        print(f"\n[FAIL] {len(all_errors)} total error(s) found:", file=sys.stderr)
        for err in all_errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print("\nALL CHECKS PASSED (0 errors).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
