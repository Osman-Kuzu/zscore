import unittest
import zscore as m

class T(unittest.TestCase):
    def test_center(self):
        out = m.zscore([1.0, 2.0, 3.0])
        self.assertAlmostEqual(sum(out) / len(out), 0.0)
        self.assertLess(out[0], 0)
        self.assertGreater(out[2], 0)

    def test_flat(self):
        with self.assertRaises(ValueError):
            m.zscore([2.0, 2.0, 2.0])


    def test_sample(self):
        out = m.zscore([1.0, 2.0, 3.0], sample=True)
        self.assertEqual(out, [-1.0, 0.0, 1.0])

if __name__ == "__main__":
    unittest.main()
