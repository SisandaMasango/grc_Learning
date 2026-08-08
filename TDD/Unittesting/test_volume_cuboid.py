import sys
import os 
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '.')))
from volume_cuboid import cuboid_volume
import unittest

class TestCuboid(unittest.TestCase):
    def test_volume(self):
        self.assertAlmostEqual(cuboid_volume(2),8)
        self.assertAlmostEqual(cuboid_volume(1),1)
        self.assertAlmostEqual(cuboid_volume(0), 0)
        self.assertAlmostEqual(cuboid_volume(5.5),166.375)

if __name__ == '__main__':
    unittest.main()