import unittest
from src.rrf_merger import RRFMerger

class TestRRFMerger(unittest.TestCase):
    def setUp(self):
        self.merger = RRFMerger(k=60)

    def test_single_list(self):
        l1 = ["A", "B", "C"]
        results = self.merger.fuse([l1])
        
        self.assertEqual(len(results), 3)
        self.assertEqual(results[0][0], "A")
        # Score for A = 1 / (60 + 1)
        self.assertAlmostEqual(results[0][1], 1.0/61.0)
        self.assertEqual(results[1][0], "B")

    def test_multiple_lists(self):
        l1 = ["A", "B", "C"]
        l2 = ["C", "A", "D"]
        results = self.merger.fuse([l1, l2])
        
        scores = {doc: score for doc, score in results}
        
        # A is rank 1 in l1, rank 2 in l2 -> 1/61 + 1/62
        expected_a = (1.0/61.0) + (1.0/62.0)
        # B is rank 2 in l1 -> 1/62
        expected_b = 1.0/62.0
        # C is rank 3 in l1, rank 1 in l2 -> 1/63 + 1/61
        expected_c = (1.0/63.0) + (1.0/61.0)
        # D is rank 3 in l2 -> 1/63
        expected_d = 1.0/63.0

        self.assertAlmostEqual(scores["A"], expected_a)
        self.assertAlmostEqual(scores["B"], expected_b)
        self.assertAlmostEqual(scores["C"], expected_c)
        self.assertAlmostEqual(scores["D"], expected_d)
        
        # Top rank should be A since A's sum is highest
        self.assertEqual(results[0][0], "A")
        
    def test_empty_lists(self):
        results = self.merger.fuse([[], []])
        self.assertEqual(len(results), 0)

if __name__ == "__main__":
    unittest.main()
