from PERSONAL_EXPENSE_TRACKER.expense_tracker import ExpenseTracker


def test_expense_totals_use_decimal_arithmetic(tmp_path):
    tracker = ExpenseTracker(tmp_path / "expenses.json")

    tracker.add_expense("Snack", 0.10, "Food")
    tracker.add_expense("Lunch", 0.20, "Food")
    rounded = tracker.add_expense("Tax", 1.005, "Fees")

    assert rounded["amount"] == 1.01
    assert tracker.total_expenses() == 1.31
    assert tracker.category_summary() == {"Food": 0.30, "Fees": 1.01}
