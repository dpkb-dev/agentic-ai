Quick Start: Everything you need to run and test

This quick start covers the essential commands to run Python CLI, tests, and optional Java from a Python environment.

Python quick start
- From repo root: python try_test/binary_search.py
- From within try_test: python binary_search.py
- Common options:
  - -a, --array: comma-separated ints (default 1,2,3,4,5,6,7,8,9,10)
  - -t, --target: target value (default 7)
  - -m, --method: iter, rec, or both (default both)
  - --show-array: print the array being searched
- Examples:
  - python try_test/binary_search.py
  - python try_test/binary_search.py --array 1,2,3,4 --target 3 --method rec

Python tests quick start
- cd try_test
- python test_binary_search.py

Running the provided script
- bash run.sh (from try_test) or: cd try_test; bash run.sh

Java from Python environment (optional)
- Prereqs: JDK installed; javac and java on PATH
- Run from Python using subprocess (examples):
  - Unix-like: subprocess.run(["bash","-lc","cd try_test && javac BinarySearch.java && java BinarySearch"], check=True)
  - Windows: subprocess.run(["cmd","/c","cd try_test && javac BinarySearch.java && java BinarySearch"], check=True)
- Output capture in Python:
  - result = subprocess.run(["bash","-lc","cd try_test && javac BinarySearch.java && java BinarySearch"], capture_output=True, text=True, check=True)
  - print(result.stdout)
- Docker option:
  - docker run --rm -v "$PWD/try_test:/work" -w /work openjdk:17-jdk bash -lc "javac BinarySearch.java && java BinarySearch"
- Java files location:
  - try_test/BinarySearch.java
  - try_test/binary_search.java
- Direct terminal run (optional):
  - cd try_test
  - javac BinarySearch.java
  - java BinarySearch
  - javac binary_search.java; java binary_search

Notes
- The Python CLI is the primary path for quick tests in a Python environment.
- Java is optional and can be tested with the provided notes if you want to exercise cross-language execution.
- If you want to start using this in a project, you can convert try_test into a proper Python package by adding __init__.py, but it is not required for the current usage.
