from expenses import ExpenseTracker

class TestExpenseTracker:

    def test_total_zero(self):
        tracker = ExpenseTracker()
        total = tracker.total()
        assert total == 0

    def test_total_sums_all_expenses(self):
        tracker = ExpenseTracker()
        tracker.add("coffee", 3)
        tracker.add("tobacco", 6)
        total = tracker.total()
        assert total == 9