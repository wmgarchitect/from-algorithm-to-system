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
| 2 | Data and algorithms | Python | Chapters 2.1 to 2.19 |
| 3 | Software design | Python | Chapters 3.1 to 3.16 |
| 4 | Geometry and computational design | Python, C# | Chapters 4.1 to 4.21 |
| 5 | BIM and AEC data | Python | Chapters 5.1 to 5.23 |
| 6 | C# and .NET for AEC tools | C# | Planned |
| 7 | AI in design tools | Python | Planned |
| 8 | Case studies in real code | Python, C# | Planned |

Volume 1 builds one small teaching tool, `ifc-auditor`, a step per
chapter. From Volume 2 on, every chapter applies its subject to an
architectural case of its own; no project runs through the book.

## Layout

```
python/v1/ch01/ ... ch15/   one folder per chapter: examples, the
                            ifc-auditor step, the chapter task
python/v2/ch01/ ... ch19/   examples and the chapter task
python/v3/ch01/ ... ch16/   examples and the chapter task
python/v4/ch01/ ...         examples and the chapter task;
                            requirements.txt: numpy, rhino3dm
python/v5/ch01/ ... ch23/   examples and the chapter task;
                            requirements.txt: ifcopenshell,
                            ifctester, bcf-client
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
