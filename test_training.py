import unittest
import os
import tempfile
from training_logic import TrainingPlanner

class TestTrainingPlanner(unittest.TestCase):
    def setUp(self):
        self.tmp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".json")
        self.filename = self.tmp_file.name
        self.planner = TrainingPlanner(filename=self.filename)

    def tearDown(self):
        os.unlink(self.filename)

    # Позитивные тесты
    def test_add_training(self):
        t = self.planner.add_training("2025-06-01", "бег", "30")
        self.assertEqual(len(self.planner.trainings), 1)
        self.assertEqual(t.duration, 30.0)

    def test_filter_by_type(self):
        self.planner.add_training("2025-06-01", "бег", "30")
        self.planner.add_training("2025-06-02", "плавание", "45")
        filtered = self.planner.filter_by_type("бег")
        self.assertEqual(len(filtered), 1)

    def test_filter_by_date(self):
        self.planner.add_training("2025-06-01", "бег", "30")
        self.planner.add_training("2025-06-02", "плавание", "45")
        filtered = self.planner.filter_by_date("2025-06-01")
        self.assertEqual(len(filtered), 1)

    # Негативные тесты
    def test_invalid_date(self):
        with self.assertRaises(ValueError):
            self.planner.add_training("31-12-2025", "бег", "30")

    def test_negative_duration(self):
        with self.assertRaises(ValueError):
            self.planner.add_training("2025-06-01", "бег", "-10")

    def test_zero_duration(self):
        with self.assertRaises(ValueError):
            self.planner.add_training("2025-06-01", "бег", "0")

    def test_empty_type(self):
        with self.assertRaises(ValueError):
            self.planner.add_training("2025-06-01", "", "30")

if __name__ == "__main__":
    unittest.main()