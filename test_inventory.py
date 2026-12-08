import unittest
from unittest.mock import patch

from console_demo import show_boxes_needed
from inventory import boxes_needed


class InventoryTests(unittest.TestCase):
    def test_rounds_up(self):
        self.assertEqual(boxes_needed(11, 5), 3)

    def test_empty_batch(self):
        self.assertEqual(boxes_needed(0, 5), 0)

    def test_invalid_capacity(self):
        with self.assertRaises(ValueError):
            boxes_needed(11, 0)

    def test_print_output(self):
        with patch("builtins.print") as print_mock:
            show_boxes_needed(11, 5)
            print_mock.assert_called_once_with("Нужно коробок: 3")
