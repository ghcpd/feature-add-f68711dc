"""Synthetic tests for regression in None value formatting behavior.

The string literal "None" should be treated the same as Python's None
when none_format is configured — both should be replaced by the
none_format value in the rendered output.
"""
from __future__ import annotations

from prettytable import PrettyTable


class TestNoneStringReplacement:
    """Tests that the string 'None' is replaced by none_format just like
    Python None is."""

    def test_string_none_replaced_when_none_format_set(self) -> None:
        """When none_format is set globally, the string 'None' in data should
        be replaced by the none_format value in the rendered output."""
        table = PrettyTable(["A", "B"], none_format="N/A")
        table.add_row(["hello", "None"])
        output = table.get_string()
        # The string "None" should appear as "N/A" in the output
        assert "N/A" in output
        # And the literal "None" should NOT appear as data
        lines = output.strip().split("\n")
        data_line = lines[3]  # The data row (after top border, header, header border)
        assert "None" not in data_line

    def test_string_none_replaced_per_column(self) -> None:
        """When none_format is set for a specific column, the string 'None'
        in that column should be replaced."""
        table = PrettyTable(["Name", "Value"])
        table.none_format["Value"] = "—"
        table.add_row(["item", "None"])
        output = table.get_string()
        lines = output.strip().split("\n")
        data_line = lines[3]
        # "None" should be replaced by "—" in the Value column
        assert "—" in data_line

    def test_python_none_and_string_none_both_replaced(self) -> None:
        """Both Python None and string 'None' should produce the same
        output when none_format is set."""
        table = PrettyTable(["Col1", "Col2", "Col3"])
        table.none_format = "N/A"
        table.add_row(["a", None, "None"])
        output = table.get_string()
        lines = output.strip().split("\n")
        data_line = lines[3]
        # Count occurrences of "N/A" in the data line - should be 2
        assert data_line.count("N/A") == 2

    def test_none_format_width_accounts_for_string_none(self) -> None:
        """Column width should be computed using the none_format replacement
        value even when the cell contains the string 'None'."""
        table = PrettyTable(["X"])
        table.none_format = "REPLACED"
        table.add_row(["None"])
        output = table.get_string()
        # "REPLACED" is 8 chars, wider than "None" (4 chars)
        # The column should be wide enough for "REPLACED"
        lines = output.strip().split("\n")
        data_line = lines[3]
        assert "REPLACED" in data_line

    def test_custom_format_still_receives_python_none(self) -> None:
        """When custom_format is set and none_format is NOT set, the
        custom formatter should still receive Python None values."""
        table = PrettyTable(["A", "B"])
        table.custom_format["B"] = lambda f, v: f"custom_{v}"
        table.add_row(["hello", None])
        output = table.get_string()
        lines = output.strip().split("\n")
        data_line = lines[3]
        assert "custom_None" in data_line
