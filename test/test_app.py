import unittest
from src.airplane import Aeroplane

class TestAeroplane(unittest.TestCase):
    def test_comparison(self):
        p1 = Aeroplane("A", "RU", 100, 1000)
        p2 = Aeroplane("B", "RU", 200, 5000)
        self.assertTrue(p2 > p1) # Высота
        self.assertTrue(p2.compare_speed(p1) is False) # Скорость

    def test_to_dict(self):
        p = Aeroplane("A", "RU", 100, 1000)
        self.assertIsInstance(p.to_dict(), dict)

if __name__ == '__main__':
    unittest.main()