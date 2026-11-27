
# ==========================================
# GRAPH AND TREE TOOLKIT TESTS
# ==========================================

import unittest

import graph
import tree


class GraphTests(unittest.TestCase):

    def setUp(self):
        self.simple_graph = {
            0: [1, 2],
            1: [0, 2],
            2: [0, 1, 3],
            3: [2]
        }

    def test_bfs(self):
        self.assertEqual(
            graph.bfs(self.simple_graph, 0),
            [0, 1, 2, 3]
        )

    def test_dfs(self):
        self.assertEqual(
            graph.dfs(self.simple_graph, 0),
            [0, 1, 2, 3]
        )

    def test_bfs_missing_node(self):
        self.assertEqual(graph.bfs(self.simple_graph, 10), [])

    def test_dfs_missing_node(self):
        self.assertEqual(graph.dfs(self.simple_graph, 10), [])

    def test_adjacency_list_to_matrix(self):
        expected = [
            [0, 1, 1, 0],
            [1, 0, 1, 0],
            [1, 1, 0, 1],
            [0, 0, 1, 0]
        ]

        self.assertEqual(
            graph.adjacency_list_to_matrix(self.simple_graph),
            expected
        )

    def test_adjacency_matrix_to_list(self):
        matrix = [
            [0, 1, 0],
            [1, 0, 1],
            [0, 1, 0]
        ]

        expected = {
            0: [1],
            1: [0, 2],
            2: [1]
        }

        self.assertEqual(
            graph.adjacency_matrix_to_list(matrix),
            expected
        )

    def test_dijkstra(self):
        weighted_graph = {
            0: {1: 4, 2: 2},
            1: {0: 4, 2: 1, 3: 5},
            2: {0: 2, 1: 1, 3: 8},
            3: {1: 5, 2: 8}
        }

        expected = {
            0: 0,
            1: 3,
            2: 2,
            3: 8
        }

        self.assertEqual(
            graph.dijkstra(weighted_graph, 0),
            expected
        )

    def test_dijkstra_negative_weight(self):
        weighted_graph = {
            0: {1: -2},
            1: {}
        }

        with self.assertRaises(ValueError):
            graph.dijkstra(weighted_graph, 0)

    def test_cycle_detection_true(self):
        cyclic_graph = {
            0: [1, 2],
            1: [0, 2],
            2: [0, 1]
        }

        self.assertTrue(graph.has_cycle(cyclic_graph))

    def test_cycle_detection_false(self):
        acyclic_graph = {
            0: [1],
            1: [0, 2],
            2: [1]
        }

        self.assertFalse(graph.has_cycle(acyclic_graph))

    def test_connected_components(self):
        disconnected_graph = {
            0: [1],
            1: [0],
            2: [3],
            3: [2],
            4: []
        }

        components = graph.connected_components(
            disconnected_graph
        )

        self.assertEqual(len(components), 3)
        self.assertEqual(
            sorted(len(component) for component in components),
            [1, 2, 2]
        )

    def test_topological_sort(self):
        directed_graph = {
            0: [1, 2],
            1: [3],
            2: [3],
            3: []
        }

        result = graph.topological_sort(directed_graph)

        self.assertEqual(len(result), 4)

        positions = {
            node: index
            for index, node in enumerate(result)
        }

        for node, neighbors in directed_graph.items():
            for neighbor in neighbors:
                self.assertLess(
                    positions[node],
                    positions[neighbor]
                )

    def test_topological_sort_cycle(self):
        cyclic_graph = {
            0: [1],
            1: [2],
            2: [0]
        }

        with self.assertRaises(ValueError):
            graph.topological_sort(cyclic_graph)

    def test_prim_mst(self):
        weighted_graph = {
            0: {1: 4, 2: 2},
            1: {0: 4, 2: 1, 3: 5},
            2: {0: 2, 1: 1, 3: 8},
            3: {1: 5, 2: 8}
        }

        edges, total = graph.prim_mst(weighted_graph, 0)

        self.assertEqual(len(edges), 3)
        self.assertEqual(total, 8)

    def test_kruskal_mst(self):
        weighted_graph = {
            0: {1: 4, 2: 2},
            1: {0: 4, 2: 1, 3: 5},
            2: {0: 2, 1: 1, 3: 8},
            3: {1: 5, 2: 8}
        }

        edges, total = graph.kruskal_mst(weighted_graph)

        self.assertEqual(len(edges), 3)
        self.assertEqual(total, 8)


class TreeTests(unittest.TestCase):

    def setUp(self):
        self.root = tree.build_bst(
            [50, 30, 70, 20, 40, 60, 80]
        )

    def test_insert(self):
        root = tree.insert(None, 10)

        self.assertEqual(root.value, 10)

    def test_search_existing(self):
        self.assertTrue(tree.search(self.root, 40))

    def test_search_missing(self):
        self.assertFalse(tree.search(self.root, 100))

    def test_find_min(self):
        self.assertEqual(tree.find_min(self.root), 20)

    def test_inorder(self):
        self.assertEqual(
            tree.inorder(self.root),
            [20, 30, 40, 50, 60, 70, 80]
        )

    def test_preorder(self):
        self.assertEqual(
            tree.preorder(self.root),
            [50, 30, 20, 40, 70, 60, 80]
        )

    def test_postorder(self):
        self.assertEqual(
            tree.postorder(self.root),
            [20, 40, 30, 60, 80, 70, 50]
        )

    def test_level_order(self):
        self.assertEqual(
            tree.level_order(self.root),
            [50, 30, 70, 20, 40, 60, 80]
        )

    def test_tree_height(self):
        self.assertEqual(tree.tree_height(self.root), 3)

    def test_count_nodes(self):
        self.assertEqual(tree.count_nodes(self.root), 7)

    def test_delete_leaf(self):
        root = tree.delete(self.root, 20)

        self.assertFalse(tree.search(root, 20))
        self.assertEqual(
            tree.inorder(root),
            [30, 40, 50, 60, 70, 80]
        )

    def test_delete_node_with_two_children(self):
        root = tree.delete(self.root, 50)

        self.assertFalse(tree.search(root, 50))
        self.assertEqual(
            tree.inorder(root),
            [20, 30, 40, 60, 70, 80]
        )

    def test_empty_tree(self):
        self.assertEqual(tree.inorder(None), [])
        self.assertEqual(tree.preorder(None), [])
        self.assertEqual(tree.postorder(None), [])
        self.assertEqual(tree.level_order(None), [])
        self.assertEqual(tree.tree_height(None), 0)
        self.assertEqual(tree.count_nodes(None), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
