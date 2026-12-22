import unittest

from rescue_route import bfs, ids, ucs


class TestRescueRoute(unittest.TestCase):
    def test_bfs_path(self):
        self.assertEqual(bfs("A", "L"), ["A", "B", "D", "H", "K", "L"])

    def test_ucs_path_and_cost(self):
        path, cost = ucs("A", "L")
        self.assertEqual(path, ["A", "B", "E", "H", "K", "L"])
        self.assertEqual(cost, 8)

    def test_ids_path(self):
        self.assertEqual(ids("A", "L"), ["A", "B", "D", "H", "K", "L"])

    def test_unreachable_goal_returns_none(self):
        # "L" has no outgoing edges, so no route back to "A" exists.
        self.assertIsNone(bfs("L", "A"))
        self.assertEqual(ucs("L", "A"), (None, None))
        self.assertIsNone(ids("L", "A"))


if __name__ == "__main__":
    unittest.main()
