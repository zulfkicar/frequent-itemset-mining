"""Verify study.ipynb in a fresh kernel, optionally replacing both saved outputs."""
import argparse
import csv
import io
import json
import os
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
BOOK = HERE / "study.ipynb"
TRIALS = HERE / "trials.csv"
RULES = HERE / "rules.csv"


def configure(work):
    os.environ.update(PYTHONDONTWRITEBYTECODE="1", PYTHONHASHSEED="0", MPLBACKEND="Agg",
                      OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1",
                      NUMEXPR_NUM_THREADS="1", IPYKERNEL_CELL_NAME="<cell>")
    for key in ("IPYTHONDIR", "JUPYTER_RUNTIME_DIR", "MPLCONFIGDIR", "JUPYTER_CONFIG_DIR",
                "JUPYTER_DATA_DIR", "XDG_CACHE_HOME", "TEMP", "TMP", "TMPDIR"):
        path = Path(work, key)
        path.mkdir()
        os.environ[key] = str(path)


def validate(book):
    import nbformat
    nbformat.validate(book)
    code = [cell for cell in book.cells if cell.cell_type == "code"]
    assert [cell.execution_count for cell in code] == list(range(1, len(code) + 1))
    outputs = [out for cell in code for out in cell.outputs]
    assert all(out.output_type != "error" and out.get("name") != "stderr" for out in outputs)
    figures = [out for out in outputs if "image/png" in out.get("data", {})]
    assert len(figures) == 10 and len(code) == 25
    print(f"Validated {len(code)} executed cells and {len(figures)} embedded PNG figures.")


def structural(rows):
    return [{k: str(v) if v is not None else "" for k, v in row.items()
             if not k.endswith("_ns") and k != "peak_bytes"} for row in rows]


def run(save):
    import nbformat as nb
    from nbclient import NotebookClient

    book = nb.read(BOOK, as_version=4)
    if not save:
        validate(book)
    for cell in book.cells:
        if cell.cell_type == "code":
            cell.outputs = []
            cell.execution_count = None
    # Retrieve records after the study without adding file writes to interactive cells.
    book.cells.append(nb.v4.new_code_cell("import json\nprint(json.dumps([trials,rule_records]))"))
    client = NotebookClient(book, timeout=180, kernel_name="python3", record_timing=False,
                            shutdown_kernel="immediate")
    client.execute(cwd=str(HERE))
    export = book.cells.pop()
    rows, rules = json.loads("".join(out.text for out in export.outputs))
    assert len(rows) == 2352 and len(rules) == 5
    from collections import Counter
    assert Counter(x["mode"] for x in rows) == {"wall":1472,"peak":368,"order":512}
    for x in rows:
        assert (x["peak_bytes"] is not None) == (x["mode"]=="peak")
        assert (x["wall_ns"] is not None) == (x["mode"]!="peak")
        assert x["tested"] <= x["joins"]
    for r in rules:
        for split,n in (("train_",365),("test_",157)):
            a,b,ab = (r[split+k] for k in ("a","b","ab"))
            assert 0 <= ab <= min(a,b) <= n
            assert r[split+"confidence"] == ab/a and r[split+"lift"] == ab*n/(a*b)
        assert 0 <= r["top_five"] <= r["eligible"] <= 1
    validate(book)
    if save:
        for path,records in ((TRIALS,rows),(RULES,rules)):
            stream = io.StringIO()
            writer = csv.DictWriter(stream, fieldnames=records[0], lineterminator="\n")
            writer.writeheader()
            writer.writerows(records)
            path.write_bytes(stream.getvalue().encode())
        nb.write(book, BOOK)
        print("Replaced study.ipynb, trials.csv and rules.csv with the fresh run.")
    else:
        with TRIALS.open(encoding="utf8", newline="") as f:
            saved = list(csv.DictReader(f))
        assert structural(rows) == structural(saved), "Trial structure differs from trials.csv"
        with RULES.open(encoding="utf8", newline="") as f:
            assert structural(rules) == list(csv.DictReader(f)), "Rule audit mismatch"
        print("Matched five complete rule records, including bootstrap frequencies.")
        print(f"Matched every non-timing, non-memory field in {len(rows):,} saved records.")


if __name__ == "__main__":
    if sys.platform == "win32":
        import asyncio
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    if not __debug__ or os.environ.get("PYTHONOPTIMIZE"):
        sys.exit("Run without optimization so the notebook's assertions execute.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--save", action="store_true", help="replace notebook outputs and CSV")
    args = parser.parse_args()
    with TemporaryDirectory(prefix=".kernel-", dir=HERE) as work:
        configure(work)
        run(args.save)
