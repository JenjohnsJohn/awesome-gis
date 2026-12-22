import unittest
import app

class Tests(unittest.TestCase):
    def test_distance_and_bounds(self):
        self.assertAlmostEqual(app.distance_km((0,0),(0,1)),111.195,places=3)
        self.assertEqual(app.distance_km((10,20),(10,20)),0)
        with self.assertRaises(ValueError):
            app.distance_km((91,0),(0,0))

if __name__ == "__main__":
    unittest.main()
