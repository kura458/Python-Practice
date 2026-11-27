
# ==========================================
# GRAPH AND TREE ALGORITHMS TOOLKIT
# MAIN PROGRAM
# ==========================================

import graph
import tree


def get_integer_list():
    try:
        values = input(
            "Enter integers separated by commas: "
        )

        if not values.strip():
            return []

        return [
            int(value.strip())
            for value in values.split(",")
        ]

    except ValueError:
        print("Please enter valid integers.")
        return None


def get_graph():
    """
    Example:
    0:1,2;1:0,2;2:0,1
    """
    print("\nEnter an adjacency list.")
    print("Format: 0:1,2;1:0,2;2:0,1")
    print("Use empty values for isolated nodes: 3:")

    text = input("Graph: ").strip()

    result = {}

    try:
        if not text:
            return result

        for part in text.split(";"):
            node_text, neighbors_text = part.split(":", 1)
            node = int(node_text.strip())

            neighbors = []

            if neighbors_text.strip():
                neighbors = [
                    int(value.strip())
                    for value in neighbors_text.split(",")
                ]

            result[node] = neighbors

        return result

    except ValueError:
        print("Invalid graph format.")
        return None


def get_weighted_graph():
    """
    Example:
    0:1=4,2=2;1:0=4,2=1;2:0=2,1=1
    """
    print("\nEnter a weighted adjacency list.")
    print("Format: 0:1=4,2=2;1:0=4,2=1;2:0=2,1=1")

    text = input("Weighted graph: ").strip()

    result = {}

    try:
        if not text:
            return result

        for part in text.split(";"):
            node_text, neighbors_text = part.split(":", 1)
            node = int(node_text.strip())

            result[node] = {}

            if neighbors_text.strip():
                for item in neighbors_text.split(","):
                    neighbor_text, weight_text = item.split("=")

                    neighbor = int(neighbor_text.strip())
                    weight = float(weight_text.strip())

                    result[node][neighbor] = weight

        return result

    except ValueError:
        print("Invalid weighted graph format.")
        return None


def graph_menu():
    while True:
        print("\n========== GRAPH ALGORITHMS ==========")
        print("1. Breadth-First Search (BFS)")
        print("2. Depth-First Search (DFS)")
        print("3. Adjacency List to Matrix")
        print("4. Adjacency Matrix to List")
        print("5. Dijkstra's Shortest Path")
        print("6. Cycle Detection")
        print("7. Connected Components")
        print("8. Topological Sorting")
        print("9. Prim's Algorithm")
        print("10. Kruskal's Algorithm")
        print("0. Back to Main Menu")

        choice = input("\nChoose an algorithm: ").strip()

        if choice == "0":
            break

        if choice in ("1", "2", "3", "6", "7", "8"):
            graph_data = get_graph()

            if graph_data is None:
                continue

            try:
                if choice == "1":
                    start = int(input("Starting node: "))
                    print("BFS:", graph.bfs(graph_data, start))

                elif choice == "2":
                    start = int(input("Starting node: "))
                    print("DFS:", graph.dfs(graph_data, start))

                elif choice == "3":
                    matrix = graph.adjacency_list_to_matrix(graph_data)

                    print("Adjacency Matrix:")
                    for row in matrix:
                        print(row)

                elif choice == "6":
                    print("Contains cycle:", graph.has_cycle(graph_data))

                elif choice == "7":
                    print("Connected Components:")
                    print(graph.connected_components(graph_data))

                elif choice == "8":
                    print("Topological Order:")
                    print(graph.topological_sort(graph_data))

            except ValueError as error:
                print("Error:", error)

        elif choice == "4":
            matrix_data = input(
                "Enter matrix rows separated by semicolons "
                "(example: 0,1;1,0): "
            )

            try:
                matrix = [
                    [int(value.strip()) for value in row.split(",")]
                    for row in matrix_data.split(";")
                ]

                if any(len(row) != len(matrix) for row in matrix):
                    raise ValueError("Matrix must be square.")

                print(
                    "Adjacency List:",
                    graph.adjacency_matrix_to_list(matrix)
                )

            except ValueError as error:
                print("Error:", error)

        elif choice == "5":
            graph_data = get_weighted_graph()

            if graph_data is not None:
                try:
                    start = int(input("Starting node: "))
                    print("Shortest distances:")
                    print(graph.dijkstra(graph_data, start))

                except ValueError as error:
                    print("Error:", error)

        elif choice in ("9", "10"):
            graph_data = get_weighted_graph()

            if graph_data is None:
                continue

            try:
                if choice == "9":
                    start_text = input(
                        "Starting node (press Enter for default): "
                    ).strip()

                    start = (
                        int(start_text)
                        if start_text
                        else None
                    )

                    edges, total = graph.prim_mst(
                        graph_data, start
                    )

                else:
                    edges, total = graph.kruskal_mst(
                        graph_data
                    )

                print("Minimum Spanning Tree edges:")

                for edge in edges:
                    print(edge)

                print("Total weight:", total)

            except ValueError as error:
                print("Error:", error)

        else:
            print("Invalid option. Try again.")


def tree_menu():
    root = None

    while True:
        print("\n========== TREE ALGORITHMS ==========")
        print("1. Create Binary Search Tree")
        print("2. Insert Node")
        print("3. Search Node")
        print("4. Delete Node")
        print("5. Inorder Traversal")
        print("6. Preorder Traversal")
        print("7. Postorder Traversal")
        print("8. Level-Order Traversal")
        print("9. Tree Height")
        print("10. Count Nodes")
        print("0. Back to Main Menu")

        choice = input("\nChoose an algorithm: ").strip()

        if choice == "0":
            break

        elif choice == "1":
            values = get_integer_list()

            if values is not None:
                root = tree.build_bst(values)
                print("Binary Search Tree created.")

        elif choice == "2":
            value = get_integer_list()

            if value is not None and len(value) == 1:
                root = tree.insert(root, value[0])
                print("Node inserted.")

            else:
                print("Enter exactly one integer.")

        elif choice == "3":
            value = get_integer_list()

            if value is not None and len(value) == 1:
                print(
                    "Found:",
                    tree.search(root, value[0])
                )

            else:
                print("Enter exactly one integer.")

        elif choice == "4":
            value = get_integer_list()

            if value is not None and len(value) == 1:
                root = tree.delete(root, value[0])
                print("Node deleted if it existed.")

            else:
                print("Enter exactly one integer.")

        elif choice == "5":
            print("Inorder:", tree.inorder(root))

        elif choice == "6":
            print("Preorder:", tree.preorder(root))

        elif choice == "7":
            print("Postorder:", tree.postorder(root))

        elif choice == "8":
            print("Level Order:", tree.level_order(root))

        elif choice == "9":
            print("Tree Height:", tree.tree_height(root))

        elif choice == "10":
            print("Total Nodes:", tree.count_nodes(root))

        else:
            print("Invalid option. Try again.")


def main():
    while True:
        print("\n========================================")
        print("       GRAPH AND TREE TOOLKIT")
        print("========================================")
        print("1. Graph Algorithms")
        print("2. Tree Algorithms")
        print("0. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            graph_menu()

        elif choice == "2":
            tree_menu()

        elif choice == "0":
            print("Thank you for using the toolkit!")
            break

        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()
