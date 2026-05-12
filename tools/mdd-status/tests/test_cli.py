import tempfile
import unittest
from pathlib import Path

from mdd_status.cli import (
    collect_size_report,
    collect_slices,
    render_report,
    render_size_report,
)


class StatusReportTest(unittest.TestCase):
    def test_reports_non_implemented_slices(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write(
                root / "mdd" / "payments.md",
                """---
type: mdd-slice
title: Payments
status:
  implementation:
    status: not-implemented
---

# Payments
""",
            )

            report = render_report(collect_slices(root / "mdd"))

            self.assertIn("Slices not implemented:", report)
            self.assertIn("  - Payments [not-implemented]", report)

    def test_reports_not_implemented_headings_inside_implemented_slice(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write(
                root / "mdd" / "gameplay.md",
                """---
type: mdd-slice
title: Gameplay
status:
  implementation:
    status: implemented
---

# Gameplay

## Behavior: Existing

# Not Implemented

## Behavior: Rematch

### Detail: Ignored Because It Is Not A Child Behavior Heading
""",
            )

            report = render_report(collect_slices(root / "mdd"))

            self.assertIn(
                "Behaviors marked not implemented inside implemented slices:",
                report,
            )
            self.assertIn("  Gameplay", report)
            self.assertIn("    - Behavior: Rematch", report)
            self.assertNotIn("Detail: Ignored", report)

    def test_reports_all_implemented_when_no_gaps(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write(
                root / "mdd" / "core.md",
                """---
type: mdd-slice
title: Core
status:
  implementation:
    status: implemented
---

# Core
""",
            )

            report = render_report(collect_slices(root / "mdd"))

            self.assertEqual(report, "Everything in the MDD is marked implemented.")

    def test_reports_size_metrics_for_mdd_and_referenced_implementation(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write(
                root / "mdd" / "core.md",
                """---
type: mdd-slice
title: Core
status:
  implementation:
    status: implemented
    files:
      - ../src/core.py
      - ../src/core.py
      - ../src/missing.py
---

# Core

## Behavior: Existing
""",
            )
            write(
                root / "src" / "core.py",
                """def a():
    return 1

def b():
    return 2
""",
            )

            report = render_size_report(
                collect_size_report(collect_slices(root / "mdd"))
            )

            self.assertIn("Size metrics:", report)
            self.assertIn("MDD: 13 LOC,", report)
            self.assertIn("Implementation: 4 LOC,", report)
            self.assertIn("across 1 file", report)
            self.assertIn("Ratio: 0.3x LOC", report)
            self.assertIn("10x target: not met by LOC", report)
            self.assertIn("Missing implementation files:", report)
            self.assertIn("missing.py", report)


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


if __name__ == "__main__":
    unittest.main()
