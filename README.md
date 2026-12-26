# ShiftFair_

ShiftFair schedules campus volunteers for a seven-day event. It first fills as
many shifts as possible, then balances the workload. Each volunteer can work
one shift per day up to a weekly limit.

[Open the demo in Colab](https://colab.research.google.com/github/bakdaulet212/ShiftFair_/blob/pa2/ShiftFair_Demo.ipynb)
and choose **Runtime → Run all**. The [notebook](ShiftFair_Demo.ipynb)
contains the Python files, samples, 16 tests and evaluation.

| Example | Filled | Open |
|---|---:|---:|
| Monday, greedy | 1/2 | 1 |
| Monday, ShiftFair | 2/2 | 0 |
| Eight volunteers | 38/38 | 0 |
| Seven volunteers | 35/38 | 3 |

## Local run

Python 3.10 or later is sufficient. Run the commands from the project root.
Use `py -3` on Windows or `python3` on Linux if needed.

```sh
python -m unittest discover -v
python check_results.py
python shiftfair.py examples/monday.json --baseline
python shiftfair.py examples/monday.json
python shiftfair.py examples/full.json --out out-first
python shiftfair.py examples/short.json
python evaluate.py out-review
python check_results.py out-review
```

Run separately. SHORT intentionally returns 1, so a shell set to stop on
errors would stop at the baseline. COMPLETE returns 0. Invalid input or an
existing export folder returns 2. Use fresh output names for subsequent runs.
The evaluation exits 0 when its gates pass. It can take several seconds.
The full example needs no packages, network, API keys or user records.

## A two-position example

```json
{
  "cap": 1,
  "demand": [[1,1],[0,0],[0,0],[0,0],[0,0],[0,0],[0,0]],
  "availability": {"V01":"B------","V02":"M------"}
}
```

Monday first. V01 can work either block. V02 can work only the morning.
Greedy spends V01 on the morning and misses the afternoon. The default gives:

```text
COMPLETE  filled=2/2  gaps=0  Q=2
Loads: V01=1  V02=1
Mon M  V02
Mon A  V01
```

M = morning, A = afternoon, B = either, - = unavailable. Each block lasts
two hours. One daily duty maximum. The weekly cap is shared by all volunteers.
The eight-person example fills all 38 positions. At seven people, three
positions stay open. A SHORT report is a planning aid. Review the gaps before
sharing. CSV and JSON examples are under evidence/full and evidence/short.
Keep data synthetic. The CLI does not provide access control or encryption.

## Evidence map

* [SRS and tests](docs/srs.md), [task board](docs/board.md), [schedule](docs/plan.md)
  and [risk register](docs/risks.md)
* [View descriptions](docs/architecture.md), [SVG sources and PNG exports](diagrams),
  [ADR-01](docs/adr/001-flow.md), [ADR-02](docs/adr/002-local.md)
* [Protocol](docs/protocol.md), [tests](tests/test_planner.py),
  [test log](evidence/tests.txt), [measured summary](evidence/run/summary.json),
  [360 measurements](evidence/run/observations.csv), [60 cases](evidence/run/inputs.json)
* [Supervisor record](docs/supervisor-feedback.md) and [AI log](docs/ai-log.md)

## Version history

The [pa2 snapshot](https://github.com/bakdaulet212/ShiftFair_/tree/pa2)
is the original submission. The AI log on `main` summarises the key prompts in English.
The original prompts are in `docs/ai-log.md` inside the preparation bundle at `bc3de32`.
The files in `evidence/` contain the original measurements. Use a new output directory for each run.

The [preparation history](history/ShiftFair_.bundle) contains the seven
commits cited in the report. To inspect that history separately, run
`git clone history/ShiftFair.bundle preparation` and
`git -C preparation log --oneline pa2`. The bundled tag points to
`bc3de32`. The public [submission commit](https://github.com/bakdaulet212/ShiftFair_/commit/19f5d8e01dd2bc033cc391f7efc7f589f342ac8a) is `19f5d8e`.
