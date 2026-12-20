# Abasyn University Campus Shortest Path Finder

A beginner-friendly Python desktop application that finds a route between campus locations using **Breadth-First Search (BFS)**.

## Features
- Simple desktop GUI built with Python Tkinter
- Select a starting point and destination
- Finds a route with the fewest connections
- Handles same-location and unreachable-route cases
- Includes basic unit tests
- No third-party Python packages required

## Requirements
- Python 3.10 or newer
- Tkinter (included with most standard Windows Python installations)

## How to run
1. Extract the ZIP file.
2. Open the extracted folder in VS Code.
3. Open the terminal in that folder.
4. Run:

```bash
python main.py
```

## How to change campus locations
Open `campus_map.py` and edit `CAMPUS_MAP`.

Example:

```python
"Cafeteria": ["Reception", "Library"]
```

This means Cafeteria is directly connected to Reception and Library.

**Important:** The included connections are sample/demo connections, not a verified map of the actual Abasyn campus. Confirm the real walking connections and update `campus_map.py` before presenting it as an accurate campus map.

## How to run tests

```bash
python -m unittest discover -s tests -v
```

## How the algorithm works
The project uses Breadth-First Search (BFS). BFS explores locations level by level. In an unweighted graph, it finds a path with the minimum number of connections.

This version does **not** calculate real walking distance in meters or travel time. It minimizes the number of links between locations.

## Project structure

```text
Campus_Shortest_Path_Finder/
│
├── main.py
├── campus_map.py
├── README.md
└── tests/
    └── test_campus_map.py
```
