"""Check a prophecities-index release tarball: file checksums, counts and the format of every line.

Usage: python tools/verify.py prophecities-index_fr_2026-11-30-1.tar.gz

Needs Python 3.10 or later and nothing else. If the ``jsonschema`` package is installed, each line is also validated
against ``schema/shops.schema.json`` from the tarball. Exit code 0 when the tarball is valid, 1 otherwise.
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
import tarfile
from datetime import date

ID = re.compile(r"^pub_[A-Z2-7]{16}$")
RELEASE = re.compile(r"^\d{4}-\d{2}-\d{2}-[1-9]\d*$")
LICENCES = {"FR": "etalab-2.0"}  # any other country: odbl-1.0
POSTCODE_CITIES = {"Paris": "750", "Lyon": "6900", "Marseille": "130"}


def _sha256(data: bytes) -> str:
    return "sha256:" + hashlib.sha256(data).hexdigest()


def _check_line(shop: dict, manifest: dict, errors: list[str], where: str) -> int:
    """Checks that need no schema library. Returns the number of days in the series."""
    if shop.get("schema", "").split(".")[0] != manifest["schema"].split(".")[0]:
        errors.append(f"{where}: schema {shop.get('schema')} does not match the manifest")
    if shop.get("release") != manifest["release"]:
        errors.append(f"{where}: release {shop.get('release')} does not match the manifest")
    if not ID.match(shop.get("id", "")):
        errors.append(f"{where}: bad id")
    location = shop.get("location", {})
    if location.get("country") != manifest["country"]:
        errors.append(f"{where}: country {location.get('country')} in a {manifest['country']} release")
    prefix = POSTCODE_CITIES.get(location.get("city", ""))
    if "postcode" in location and (prefix is None or not location["postcode"].startswith(prefix)):
        errors.append(f"{where}: a postcode is only given in Paris, Lyon and Marseille")
    licence = shop.get("licence", {})
    if licence.get("id") != manifest["licence"]["id"]:
        errors.append(f"{where}: licence {licence.get('id')} in a {manifest['licence']['id']} release")
    if licence.get("id") != LICENCES.get(manifest["country"], "odbl-1.0"):
        errors.append(f"{where}: licence {licence.get('id')} is not the licence of {manifest['country']}")
    series = shop.get("series", [])
    days = [item.get("d", "") for item in series]
    if not series or days != sorted(set(days)):
        errors.append(f"{where}: series empty, unsorted or with a day twice")
        return len(series)
    if days[0] != shop.get("firstDay") or days[-1] != shop.get("lastDay"):
        errors.append(f"{where}: firstDay or lastDay does not match the series")
    if date.fromisoformat(days[-1]) > date.fromisoformat(manifest["cutoffDay"]):
        errors.append(f"{where}: a day after the cut-off")
    for item in series:
        if set(item) not in ({"d", "v"}, {"d", "closed"}) or item.get("closed", True) is not True:
            errors.append(f"{where}: bad series item on {item.get('d')}")
            break
    return len(series)


def verify(path: str) -> list[str]:
    errors: list[str] = []
    with tarfile.open(path, "r:gz") as tar:
        members = {m.name: m for m in tar.getmembers() if m.isfile()}
        roots = {name.split("/")[0] for name in members}
        if len(roots) != 1:
            return ["the tarball must hold one top folder"]
        root = roots.pop()
        files = {name[len(root) + 1 :]: tar.extractfile(m).read() for name, m in members.items()}  # type: ignore[union-attr]
    manifest = json.loads(files.get("manifest.json", b"{}"))
    for key in ("dataset", "country", "release", "cutoffDay", "schema", "licence", "shops", "days", "files"):
        if key not in manifest:
            errors.append(f"manifest.json: no {key}")
    if errors:
        return errors
    if not RELEASE.match(manifest["release"]):
        errors.append("manifest.json: bad release id")
    if root != f"prophecities-index_{manifest['country'].lower()}_{manifest['release']}":
        errors.append(f"top folder {root} does not match the manifest")
    for name, digest in manifest["files"].items():
        if name not in files:
            errors.append(f"{name}: listed in the manifest but missing")
        elif _sha256(files[name]) != digest:
            errors.append(f"{name}: checksum does not match the manifest")
    validator = None
    try:
        import jsonschema

        validator = jsonschema.Draft202012Validator(json.loads(files["schema/shops.schema.json"]))
    except ImportError:
        print("jsonschema is not installed: the schema check is skipped, the other checks run")
    lines = files.get("shops.jsonl", b"").decode("utf-8").split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    ids: list[str] = []
    days = 0
    for number, line in enumerate(lines, start=1):
        where = f"shops.jsonl line {number}"
        try:
            shop = json.loads(line)
        except json.JSONDecodeError:
            errors.append(f"{where}: not JSON")
            continue
        if validator is not None:
            errors.extend(f"{where}: {e.message}" for e in validator.iter_errors(shop))
        days += _check_line(shop, manifest, errors, where)
        ids.append(shop.get("id", ""))
    if ids != sorted(set(ids)):
        errors.append("shops.jsonl: ids not sorted or not unique")
    if len(lines) != manifest["shops"]:
        errors.append(f"shops.jsonl: {len(lines)} lines, the manifest says {manifest['shops']}")
    if days != manifest["days"]:
        errors.append(f"shops.jsonl: {days} days, the manifest says {manifest['days']}")
    return errors


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 1
    errors = verify(sys.argv[1])
    for error in errors:
        print(error)
    print("valid" if not errors else f"{len(errors)} problem(s)")
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
