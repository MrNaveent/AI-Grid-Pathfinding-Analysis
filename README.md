# AI Project: Grid Pathfinding Analysis

## Overview

In this project, I’m diving into two different methods to tackle the Grid Pathfinding problem. First, I’m using the A-Star algorithm, which is a heuristic-based search method designed to efficiently find the shortest path. Second, I’m exploring the SAT Reduction approach, which involves modeling the pathfinding problem as a Boolean Satisfiability (SAT) formula and solving it with the Glucose3 solver. My aim is to evaluate these methods based on their runtime, scalability, and memory usage as the grid size and complexity grow.

## Project Structure

```
.
├── src/
│   ├── problem.py           GridEnvironment definition
│   ├── solvers/
│   │   ├── a_star.py        A Implementation
│   │   └── sat_solver.py    SAT Encoding & Solving
│   └── experiments.py       Experimentation script
├── report_assets/           Generated plots and CSV data
├── requirements.txt         Python dependencies
└── README.md                This file
```

## Setup

This project requires Python 3.8+ and the libraries listed in `requirements.txt` It is better to use virtual environment.

Create virtual environment

```bash
python3 -m venv venv
```

Activate it (Mac/Linux)

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

## Usage

### 1. Running Individual Solvers

We can run the solvers directly to see them in action on a random grid.

Run A:

```bash
python3 -m src.solvers.a_star
```

Run SAT Solver:

```bash
python3 -m src.solvers.sat_solver
```

### 2. Running Experiments

To reproduce the experimental results and generate plots:

```bash
python3 -m src.experiments
```

This will:

- Try running both algorithms on grids of different sizes, starting from 5x5 and going up to 15x15.
- Save the raw results in a file called report_assets/experiment_results.csv.
- Create some comparison plots and store them in the report_assets/ folder for easy reference.

## Implementation Details

### A Algorithm

- Heuristic: Manhattan Distance ($|x_1 - x_2| + |y_1 - y_2|$).
- Data Structure: Priority Queue (`heapq`).
- Optimality: Guarantees the shortest path.

### SAT Solver

We start by turning the problem into a form that a SAT solver can understand, called Conjunctive Normal Form (CNF). Each possible situation in our grid is represented by a variable $At(x, y, t)$, which basically says: “The agent is at position $(x, y)$ at time $t$.”

To ensure the agent moves correctly, we set up a few rules:

- It must start at the given starting point and eventually reach the goal.
- It cannot move into obstacles.
- It can only make valid moves to nearby cells.
- It can only be in one place at any given moment.

We then use the python-sat library with the Glucose3 solver to find a path that satisfies all these rules. Since we don’t know how long the path will be, we start by guessing the path length based on the Manhattan distance and gradually increase it until the solver finds a valid solution.

## Results

The experiments reveal an interesting tradeoff. Method A runs incredibly fast and uses memory very efficiently in this domain, making it a great fit for the problem. On the other hand, the SAT approach highlights the strengths of general-purpose constraint solvers. The downside is that the size of the SAT encoding grows quickly—on the order of $O(N^2 \cdot k)$—so it becomes less practical for very large grids when compared to a heuristic search.

---

Author: Naveen Tiwari (ID: 2261826)

Course: Artificial Intelligence (2025-2026)
