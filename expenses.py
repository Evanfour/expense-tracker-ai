import datetime


class Expense:
    """One expense: category, amount, date and an optional note"""

    def __init__(self, category, amount, add_date=None, note=None):
        """If no date is given, use today's date. Note for extra context but is also optional"""
        if amount <= 0:
            raise ValueError(
                f"{amount} is not valid because it cannot be negative or zero"
            )
        if not category.strip():
            raise ValueError("Category needs to have a name")
        self.category = category
        self.amount = amount
        # Default is None, not today(): a default value is evaluated only once, when the method is defined.
        if add_date is None:
            add_date = datetime.date.today()
        self.date = add_date
        self.note = note


class RecurringExpense(Expense):
    """An expense that repeats, with a frequency such as monthly."""

    def __init__(self, category, amount, frequency, add_date=None, note=None):
        super().__init__(category, amount, add_date, note)
        self.frequency = frequency


class ExpenseTracker:
    def __init__(self):
        self.next_id = 1
        self.expenses = []

    def add(self, category, amount, add_date=None, note=None):
        """Store one expense."""
        expense = Expense(category, amount, add_date, note)
        expense.id = self.next_id
        self.next_id += 1
        self.expenses.append(expense)

    def delete(self, expense_id):
        """Delete one expense"""
        for e in self.expenses:
            if e.id == expense_id:
                self.expenses.remove(e)
                return
        raise ValueError(f"Id {expense_id} is not found")

    def total(self):
        """Return the sum of all expenses, or 0 if there are none."""
        result = 0
        for expense in self.expenses:
            result += expense.amount
        return result

    def total_for(self, category):
        """Return the sum of the expenses in one category."""
        result = 0
        for expense in self.expenses:
            if category == expense.category:
                result += expense.amount
        return result

    def totals_by_category(self):
        """Return a dict that maps each category to its total."""
        totals = {}
        for expense in self.expenses:
            category = expense.category
            totals[category] = totals.get(category, 0) + expense.amount
        return totals

    def total_for_month(self, year, month):
        """Return the sum of the expenses in the given month of the given year."""
        monthly_total = 0
        for expense in self.expenses:
            if year == expense.date.year and month == expense.date.month:
                monthly_total += expense.amount
        return monthly_total

    def total_for_month_by_category(self, year, month):
        """Return a dict that maps each category to its total for the given month of the given year"""
        total_month_category = {}
        for expense in self.expenses:
            if year == expense.date.year and month == expense.date.month:
                category = expense.category
                total_month_category[category] = (
                    total_month_category.get(category, 0) + expense.amount
                )
        return total_month_category
