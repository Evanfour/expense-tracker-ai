from expenses import ExpenseTracker
import datetime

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

    def test_total_for_two_categories(self):
        tracker = ExpenseTracker()
        tracker.add("coffee", 3)
        tracker.add("tobacco", 6)
        tracker.add("coffee", 5)
        total = tracker.total_for("coffee")
        assert total == 8

    def test_totals_by_category_groups_expenses(self):
        tracker = ExpenseTracker()
        tracker.add("coffee", 3)
        tracker.add("tobacco", 6)
        tracker.add("coffee", 5)
        totals = tracker.totals_by_category()
        assert totals == {"coffee": 8, "tobacco": 6}

    def test_total_for_month_counts_only_that_month(self):
        tracker = ExpenseTracker()
        tracker.add("coffee", 3 , datetime.date(2026, 4, 12))
        tracker.add("coffee", 3 , datetime.date(2027, 4, 12))
        tracker.add("coffee", 3 , datetime.date(2024, 4, 12))
        tracker.add("coffee", 3 , datetime.date(2026, 4, 11))
        tracker.add("coffee", 3 , datetime.date(2026, 12, 11))
        total = tracker.total_for_month(2026, 4)
        assert total == 6