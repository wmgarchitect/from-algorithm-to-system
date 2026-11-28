# From Algorithm to System

Code, exercises and tests for *From Algorithm to System*, a multi-volume
reference by Walid Ghanem ([archicoder.com](https://archicoder.com)) for
architects who want to become software engineers, computational designers
and builders of AEC tools.

Every code block printed in the book lives here as a file that runs, and
every chapter has tests that prove the printed output is the real output.

## Volumes

| Volume | Topic | Language | Status |
|---|---|---|---|
| 1 | Python and the craft | Python | Chapters 1.1 to 1.15 |
| 2 | Data and algorithms | Python | Planned |
| 3 | Software design | Python | Planned |
| 4 | Geometry and computational design | Python, C# | Planned |
| 5 | BIM and AEC data | Python | Planned |
| 6 | C# and .NET for AEC tools | C# | Planned |
| 7 | AI applications | Python | Planned |
| 8 | Case studies in real code | Python, C# | Planned |

The project that runs through the whole book is `ifc-auditor`, a model
checker that starts as a list of dictionaries in chapter 1.1 and ends
reading real IFC models and checking IDS requirements in Volume 5.

## Layout

```
python/v1/ch01/ ... ch15/   one folder per chapter: examples, the
                            ifc-auditor step, the chapter task
  tests/                    tests for the examples, the auditor and the task
csharp/                     C# volumes, later
```

The auditor grows one step per chapter: version 0.N.0 is chapter 1.N.

## Run a chapter

Chapters 1.1 to 1.10 share one environment:

```
cd python/v1
uv venv
uv pip install pytest pytest-cov mypy==2.3.1 ruff==0.16.9
cd ch04
python -m pytest -q --ignore=tests/test_task.py
```

(activate `.venv` first). From chapter 1.11 on, each chapter is a
uv project:

```
cd python/v1/ch14
uv run pytest -q --ignore=tests/test_task.py
```

Appendix A of the book covers installing Python, uv and Git.

## Chapter tasks

Each chapter ends with a task. `task.py` starts empty and
`tests/test_task.py` holds the acceptance cases. The task is done when

```
python -m pytest tests/test_task.py
```

passes. The repository contains no solutions, on purpose. Please do not
open pull requests with task solutions.

## Licence

MIT, see `LICENSE`. The book text is not part of this repository.
