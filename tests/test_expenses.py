import pytest
from expenses import ExpenseTracker
from expenses import Expense
from expenses import RecurringExpense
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

    def test_total_for_month_by_category_groups_only_that_month(self):
        tracker = ExpenseTracker()
        tracker.add("coffee", 3 , datetime.date(2026, 4, 12))
        tracker.add("coffee", 4 , datetime.date(2026, 4, 17))
        tracker.add("tobacco", 4 , datetime.date(2026, 4, 12))
        tracker.add("tobacco", 5 , datetime.date(2027, 4, 17))
        tracker.add("coffee", 4 , datetime.date(2024, 4, 12))
        tracker.add("tobacco", 5 , datetime.date(2026, 4, 11))
        tracker.add("coffee", 3 , datetime.date(2026, 12, 11))
        total = tracker.total_for_month_by_category(2026, 4)
        assert total == {"coffee": 7, "tobacco": 9}

    def test_id_order(self):
        tracker = ExpenseTracker()
        tracker.add("tobacco", 5 , datetime.date(2027, 4, 17))
        tracker.add("coffee", 4 , datetime.date(2024, 4, 12))
        assert tracker.expenses[0].id == 1
        assert tracker.expenses[1].id == 2

    def test_remove_id(self):
        tracker = ExpenseTracker()
        tracker.add("tobacco", 5 , datetime.date(2027, 4, 17))
        tracker.add("coffee", 2 , datetime.date(2024, 4, 12))
        tracker.add("coffee", 4 , datetime.date(2024, 4, 12))
        tracker.add("coffee", 5 , datetime.date(2024, 4, 12))
        tracker.delete(2)
        assert tracker.total() == 14

    def test_no_id_for_removal(self):
        tracker = ExpenseTracker()
        tracker.add("tobacco", 5 , datetime.date(2027, 4, 17))
        with pytest.raises(ValueError):
            tracker.delete(99)
            

class TestExpense:

    def test_date_is_today_when_not_given(self):
        expense = Expense("coffee", 3)
        assert expense.date == datetime.date.today()

    def test_given_date_is_kept(self):
        expense = Expense("coffee", 3, datetime.date(2026, 12, 3))
        assert expense.date == datetime.date(2026, 12, 3)

    def test_negative_amount(self):
        with pytest.raises(ValueError):
            Expense("coffee", -50)
            
    def test_zero_amount(self):
        with pytest.raises(ValueError):
            Expense("coffee", 0)

    def test_no_name_category(self):
        with pytest.raises(ValueError):
            Expense("", 10)

    def test_space_only_category(self):
        with pytest.raises(ValueError):
            Expense("   ", 10)

    def test_no_int_in_amount(self):
        with pytest.raises(TypeError):
            Expense("coffee", "abc")


class TestRecurringExpense:

    def test_keeps_frequency_and_parent_fields(self):
        rent = RecurringExpense("rent", 500, "monthly", datetime.date(2026, 4, 17), "half-rent")
        assert rent.category == "rent"
        assert rent.amount == 500
        assert rent.frequency == "monthly"
        assert rent.date == datetime.date(2026, 4, 17)
        assert rent.note == "half-rent"
        
