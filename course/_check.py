"""A tiny test runner for the practice files: no pytest, no setup. Each practice file calls `run(cases)`."""
from __future__ import annotations

import time
from collections.abc import Callable


def run(cases: list[tuple[str, Callable[[], object], object]], same: Callable[[object, object], bool] | None = None):
    """`cases` holds (name, a call of my function, the expected answer). Prints each result and a summary."""
    same = same or (lambda got, want: got == want)
    passed = 0
    start = time.perf_counter()
    for name, call, want in cases:
        t0 = time.perf_counter()
        try:
            got = call()
        except NotImplementedError:
            print("not written yet: replace `raise NotImplementedError` with your solution")
            return
        except Exception as exc:                        # an error is a failed case, not a crash of the runner
            print(f"FAIL  {name}: raised {type(exc).__name__}: {exc}")
            continue
        seconds = time.perf_counter() - t0
        slow = f"   (slow: {seconds:.1f}s, probably O(n²): look for a one-pass way)" if seconds > 1 else ""
        if same(got, want):
            passed += 1
            print(f"ok    {name}{slow}")
        else:
            print(f"FAIL  {name}: got {got!r}, expected {want!r}")
    print(f"\n{passed}/{len(cases)} passed in {time.perf_counter() - start:.3f}s")
