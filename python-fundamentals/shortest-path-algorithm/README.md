# Python Shortest Path Algorithm

This is a Python script I wrote to find the shortest path between nodes in a weighted graph using Dijkstra's algorithm. It is a classic computer science algorithm used to solve pathfinding problems.



## What I Learned

This project was a deep dive into algorithmic thinking, requiring me to translate the step-by-step procedure of Dijkstra's algorithm into functional Python code. My learning focused on:

- **Implementing a Shortest Path Algorithm:** Understanding the logic behind finding the most efficient path in a weighted graph by iteratively tracking and updating the "cost" to reach each node.

- **Using Core Python to Build an Algorithm:** This project combined several fundamental programming concepts to achieve a complex goal:
  - **Functions** to encapsulate the entire algorithm into a reusable block.
  - **`while` loops** to continually process the unvisited nodes.
  - **Conditional statements** (`if/else`) to determine when a shorter path has been found.
  - **Dictionary Comprehensions** for a concise and Pythonic way to initialize the `distances` and `paths` data structures.

## Features

- Implements Dijkstra's algorithm to find the shortest path in a weighted, undirected graph.
- Calculates the shortest distance from a start node to all other nodes.
- Reconstructs the sequence of nodes that form the shortest path.
- Can display the path for a single target node or for all nodes in the graph.

## Requirements

This script uses only Python's standard library, so no external packages are needed. All you need is **Python 3.x** installed.

## Usage

To run the script with the built-in example, save the code as `shortest_path.py` and execute it from your terminal:

```sh
python shortest_path.py
```

This will run the `main()` function, which finds the shortest path from node 'A' to node 'F' in a sample graph and produces the following output:

```

A-F distance: 6
Path: A -> C -> B -> F
```

## Code Overview

- **`shortest_path`**: The core function that implements Dijkstra's algorithm. It takes a graph, a start node, and an optional target node, then calculates and prints the results.
- **`main`**: An execution block that defines a sample graph and runs the algorithm to find the shortest path to a specific target.

## Technologies Used

- **Language:** Python 3
- **Key Concepts:** Dijkstra's Algorithm, Graph Theory, Dictionary Comprehensions, Data Structures
