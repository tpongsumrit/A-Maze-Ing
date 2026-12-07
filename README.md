*This project has been created as part of the 42 curriculum by ponsumri, nsomjaip*

# File Structer 
    .
    ├── .gitignore                   # [REQUIRED - III.3] Exclude Python artifacts (__pycache__, .mypy_cache, venv).
    ├── a_maze_ing.py                # [REQUIRED - IV.2] Main program; this exact filename is mandatory.
    ├── config.txt                   # [REQUIRED - IV.3] Default config must be in repo; filename may differ.
    ├── display
    │   ├── ascii_display.py         # [REQUIRED FEATURE - V] ASCII or MLX display + interactions; filename is our choice.
    │   └── __init__.py              # [OUR DESIGN] Makes display a package; not named in subject.
    ├── LICENSE.md                   # [REQUIRED - VI] Exact name at root; must allow reuse/distribution.
    ├── Makefile                     # [REQUIRED - III.2] install, run, debug, clean, lint, lint-strict.
    ├── mazegen
    │   ├── cell.py                  # [OUR DESIGN] Cell model with N/E/S/W walls; not named in subject.
    │   ├── config_parser.py         # [OUR DESIGN] Parses KEY=VALUE into Config; parsing logic is required.
    │   ├── formatter.py             # [OUR DESIGN] Writes hex maze + entry/exit/path; logic is required.
    │   ├── __init__.py              # [OUR DESIGN] Package init; exposes MazeGenerator.
    │   ├── maze_generator.py        # [REQUIRED LOGIC - VI] Unique MazeGenerator class; filename is our choice.
    │   └── solver.py                # [OUR DESIGN] Shortest path; not named in subject.
    ├── pyproject.toml               # [REQUIRED - VI] Build files for pip package mazegen-* at root; exact filename not fixed.
    ├── README.md                    # [REQUIRED - VII] Root README with mandatory sections.
    ├── tests
    │   ├── test_config_parser.py    # [RECOMMENDED - III.3] Tests not submitted/graded; not mandatory.
    │   ├── test_formatter.py        # [RECOMMENDED - III.3] Tests not submitted/graded; not mandatory.
    │   ├── test_maze_generator.py   # [RECOMMENDED - III.3] Tests not submitted/graded; not mandatory.
    │   └── test_solver.py           # [RECOMMENDED - III.3] Tests not submitted/graded; not mandatory.
    └── tools
        └── README.md                # [NOT IN SUBJECT] Optional notes; maze_analyzer.py is provided, not required to include.

    Legend: [REQUIRED] = named or explicitly required by the subject.
            [REQUIRED LOGIC/FEATURE] = must exist, but filename is our choice.
            [RECOMMENDED] = encouraged, not graded. [OUR DESIGN] = our chosen file structure.
            [NOT IN SUBJECT] = optional / not asked.

    Flow: config.txt -> utils/config_parser.py (typed params) -> mazegen/maze_generator.py (cells/walls)
          -> sort/bfs_sort.py (BFS shortest path) -> formatter.py (output file) -> display/ascii_display.py.

    Note: mazegen/ is for generating/holding the maze only. The solving algorithm lives in sort/.


# Resource 
[DFS vs. BFS Visualiztion](https://medium.com/@batu.senturk/foundational-algorithms-in-computer-science-dfs-vs-bfs-d723458eda44)
[MIT License](https://en.wikipedia.org/wiki/MIT_License)

# Description
A-Maze-Ing is a Python maze generator for the 42 curriculum. It reads a configuration file, generates a maze using Hunt-and-Kill, and uses breadth-first search (BFS) to print the shortest route from the entry to the exit.

# AI USAGE
We used Codex to review the maze generator and command-line code, diagnose configuration and import errors, and fix Flake8 and mypy issues.

# Project Detail
## Sorting Algorithm
    - BFS
        - How it's work ?  
            - BFS explores the maze layer by layer. The first time it reaches EXIT, that route is guaranteed to be the shortest.

            - It does not “pick a path and go back if wrong”. It keeps many possible paths waiting in the queue at the same time.

# MIT License
    - The MIT License on GitHub is a short, permissive open-source software license that lets others freely use, copy, modify, merge, publish, distribute, sublicense, and sell your code.
    Your only main requirement is to include the original copyright notice and permission notice in copies or substantial portions of the software