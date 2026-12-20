import unittest
from campus_map import CAMPUS_MAP, shortest_path, all_locations

class TestCampusPathFinder(unittest.TestCase):
    def test_known_route(self):
        route = shortest_path(CAMPUS_MAP, "Main Gate", "Library")
        self.assertIsNotNone(route)
        self.assertEqual(route[0], "Main Gate")
        self.assertEqual(route[-1], "Library")
        self.assertEqual(len(route) - 1, 3)

    def test_same_start_and_destination(self):
        self.assertEqual(
            shortest_path(CAMPUS_MAP, "Library", "Library"),
            ["Library"]
        )

    def test_unknown_location(self):
        self.assertIsNone(shortest_path(CAMPUS_MAP, "Hostel", "Library"))

    def test_all_locations(self):
        self.assertIn("AI Lab", all_locations())

if __name__ == "__main__":
    unittest.main()
