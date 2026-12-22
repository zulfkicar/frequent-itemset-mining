"""Offline inputs and provenance utilities for study.ipynb. No mining code here."""
import csv
import hashlib
import json
import platform
from collections import defaultdict
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"
SHA256 = {
    "chefmozcuisine.csv": "70fb1c59250039f00792b49d1c38e64c424935288f10564c463797dc828d533a",
    "chefmozaccepts.csv": "c60001bd0009826c8d8fe29a692c57249960b05d2569ffdba222f0fbcd83e8f7",
    "kr-vs-kp.data": "70a5540902b4063d3977d3e820ac5b9fe5624eb5d93709eee5d50d7a94fca205",
}


def records(filename):
    raw = (DATA / filename).read_bytes()
    if hashlib.sha256(raw).hexdigest() != SHA256[filename]:
        raise ValueError(f"Unexpected SHA-256 for {filename}. Restore the original bytes.")
    return csv.reader(raw.decode("ascii").splitlines())


def restaurants():
    tables = []
    for field, filename in [("0cuisine", "chefmozcuisine.csv"), ("1payment", "chefmozaccepts.csv")]:
        rows = records(filename)
        if next(rows) != ["placeID", "R" + field[1:]]:
            raise ValueError(f"Unexpected header in {filename}")
        grouped = defaultdict(set)
        for place, tag in rows:
            grouped[place].add((field, tag.strip().casefold()))
        tables.append(grouped)
    cuisine, payment = tables
    assert (len(cuisine), len(payment)) == (769, 615)
    return [tuple(sorted(cuisine[p] | payment[p])) for p in sorted(cuisine.keys() & payment.keys())]


def chess():
    rows = []
    for fields in records("kr-vs-kp.data"):
        if fields:
            if len(fields) != 37 or fields[-1] not in {"won", "nowin"}:
                raise ValueError("Unexpected chess row")
            rows.append(tuple(enumerate(fields[:-1])))
    return rows


def cpu():
    if platform.system() == "Windows":
        import winreg
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE,
                            r"HARDWARE\DESCRIPTION\System\CentralProcessor\0") as key:
            return winreg.QueryValueEx(key, "ProcessorNameString")[0].strip()
    return platform.processor() or platform.machine()


def digest(mapping):
    packed = json.dumps(sorted(mapping.items()), separators=(",", ":"))
    return hashlib.sha256(packed.encode()).hexdigest()
