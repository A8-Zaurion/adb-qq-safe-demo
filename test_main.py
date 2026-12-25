import unittest

from main import DemoRecord, summarize


class SummarizeTests(unittest.TestCase):
    def test_counts_synthetic_categories_in_sorted_order(self):
        result = summarize(
            (
                DemoRecord("demo-a", "blue"),
                DemoRecord("demo-b", "amber"),
                DemoRecord("demo-c", "blue"),
            )
        )

        self.assertEqual(result, {
            "record_count": 3,
            "categories": {"amber": 1, "blue": 2},
        })

    def test_empty_catalog(self):
        self.assertEqual(summarize(()), {
            "record_count": 0,
            "categories": {},
        })


if __name__ == "__main__":
    unittest.main()
