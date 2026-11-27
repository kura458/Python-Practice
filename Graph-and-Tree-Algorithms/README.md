# Graph and Tree Algorithms Toolkit

A menu-driven Python project implementing fundamental graph and tree data structures and algorithms.

## Features

### Graph Algorithms

1. Breadth-First Search (BFS)
2. Depth-First Search (DFS)
3. Adjacency List to Matrix
4. Adjacency Matrix to List
5. Dijkstra's Shortest Path
6. Cycle Detection
7. Connected Components
8. Topological Sorting
9. Prim's Minimum Spanning Tree
10. Kruskal's Minimum Spanning Tree

### Tree Algorithms

1. Binary Search Tree Creation
2. Node Insertion
3. Node Searching
4. Node Deletion
5. Inorder Traversal
6. Preorder Traversal
7. Postorder Traversal
8. Level-Order Traversal
9. Tree Height
10. Count Nodes

## Requirements

- Python 3.10 or later
- No external libraries required

## Project Structure

```text
Graph-and-Tree-Algorithms/
├── graph.py
├── tree.py
├── main.py
├── tests.py
└── README.md
```

## How to Run

Open a terminal in the project directory:

```bash
python main.py
```

Choose Graph Algorithms or Tree Algorithms from the main menu.

## Graph Input Examples

Unweighted graph:

```text
0:1,2;1:0,2;2:0,1
```

Weighted graph:

```text
0:1=4,2=2;1:0=4,2=1;2:0=2,1=1
```

For an undirected graph, enter both directions of each edge.

## Run Tests

```bash
python -m unittest tests.py -v
```

## Learning Objectives

- Understand graph representations.
- Implement graph traversal algorithms.
- Understand shortest paths and minimum spanning trees.
- Work with binary search trees.
- Practice recursion and backtracking.
- Apply automated testing using Python unittest.

## Author

Kura Lemma

## License

This project is intended for educational and learning purposes.
