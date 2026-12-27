# ShiftFair

**Midterm review · Week 5 · Git tag `mtr`**

A coordinator needs 38 two-hour duties covered in a week. ShiftFair fills
as many as availability and caps permit, then balances duty counts.
No volunteer can work twice on the same day. Only synthetic data are used.

## Run the demo

- **Offline:** download [ShiftFair.html](ShiftFair.html) and open it in a browser.
  Try 8, then 7 volunteers. Switch to Monday and compare Greedy with ShiftFair.
  The demo recalculates the roster, flags openings and downloads CSV or JSON.
- **Python without an installation:** upload [ShiftFair_Demo.ipynb](ShiftFair_Demo.ipynb)
  to [Google Colab](https://colab.research.google.com/) and choose Runtime → Run all.
  The notebook contains the Python sources, cases, tests and evaluation.
- **Local Python:** run from this directory with Python 3.10 or later.
  Standard library only. On Windows, `py -3` can replace `python`.

```sh
python -m unittest discover -v
python verify_mtr.py out-demo
python check_results.py evidence/mtr/run
python evaluate.py out-review
python check_results.py out-review
```

Use fresh folder names for each replay. The optional `node check_demo.js`
compares the HTML solver against Python. Pass the Python executable as its
first argument if `python` is unavailable.

## CLI scenarios

Run separately. A shortage is valid and returns exit code 1.

| Command | Expected output | Exit |
|---|---|---:|
| `python shiftfair.py examples/monday.json --baseline` | Greedy fills 1/2 | 1 |
| `python shiftfair.py examples/monday.json` | V02 morning, V01 afternoon | 0 |
| `python shiftfair.py examples/full.json --out out-full` | 38/38, Q = 182 | 0 |
| `python shiftfair.py examples/short.json --out out-short` | 35/38, three Sunday gaps | 1 |
| `python shiftfair.py examples/invalid.json` | demand.Mon.M | 2 |

Each request has `cap` (1–7), seven `demand` pairs [morning, afternoon]
and 1–16 IDs with seven `availability` codes. M, A, B and - mean morning,
afternoon, either and unavailable. A new export directory receives
`roster.csv` and `summary.json`. The CLI refuses an existing target.

## Review evidence

- [Word progress report](docs/MTR_Progress_Report.docx), [task board](docs/board.md),
  [plan](docs/plan.md), [burndown data](evidence/mtr/burndown.csv),
  [risk register](docs/risks.md) and [actuals log](docs/actuals.csv).
- [23 tests](evidence/mtr/tests.txt), [week 5 tests](tests/test_mtr.py),
  [input errors](evidence/mtr/demo/invalid.csv), [cap tests](evidence/mtr/demo/caps.csv)
  and [HTML parity](evidence/mtr/parity.txt).
- [60 inputs](evidence/mtr/run/inputs.json), [360 timings](evidence/mtr/run/observations.csv),
  [run summary](evidence/mtr/run/summary.json), [independent replay](evidence/mtr/verification.txt)
  and [live examples](evidence/mtr/demo).
- [Requirements](docs/srs.md), [architecture](docs/architecture.md),
  [flow decision](docs/adr/001-flow.md), [protocol](docs/protocol.md),
  [review record](docs/supervisor-feedback.md), [AI Use Statement](docs/AI_Use_Statement.md)
  and [key prompts](docs/ai-log.md).

The PA2 submission and its tag remain separate. The older records directly
under `evidence/` belong to PA2. MTR results are in `evidence/mtr/`.
The preparation bundle under `history/` holds local PA2 history. Its commit
IDs can differ from GitHub upload commits. The optional CSV importer, extra
volunteer scenario and human pilot remain open.
