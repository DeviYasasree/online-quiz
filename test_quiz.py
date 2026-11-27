import unittest
from quiz import calculate_score


class TestQuiz(unittest.TestCase):

    def test_score(self):
        answers = ["A", "B", "C"]
        correct = ["A", "B", "D"]

        self.assertEqual(calculate_score(answers, correct), 2)


if __name__ == "__main__":
    unittest.main()
