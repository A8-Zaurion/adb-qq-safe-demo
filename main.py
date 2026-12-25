"""Summarize a small, fully synthetic catalog without external services."""

from collections import Counter
from dataclasses import dataclass


@dataclass(frozen=True)
class DemoRecord:
    record_id: str
    category: str


DEMO_RECORDS = (
    DemoRecord("demo-001", "amber"),
    DemoRecord("demo-002", "blue"),
    DemoRecord("demo-003", "amber"),
)


def summarize(records):
    """Return the number of records and a sorted count for each category."""
    categories = Counter(record.category for record in records)
    return {
        "record_count": sum(categories.values()),
        "categories": dict(sorted(categories.items())),
    }


def main():
    result = summarize(DEMO_RECORDS)
    print("Offline synthetic catalog")
    print("Records: {}".format(result["record_count"]))
    for category, count in result["categories"].items():
        print("{}: {}".format(category, count))


if __name__ == "__main__":
    main()
