from backend import db_helper


def test_fetch_expenses_for_date_aug_5():
    expenses = db_helper.fetch_expenses_for_date("2024-08-05")

    assert len(expenses) == 6
    assert expenses[0]["amount"] == 350.0
    assert expenses[0]["category"] == "Rent"
    assert expenses[0]["notes"] == "Shared rent payment"

def test_fetch_expenses_for_date_invalid_date():
    expenses = db_helper.fetch_expenses_for_date("9999-08-05")

    assert len(expenses) == 0

def test_fetch_expense_summary_invaid_range():
    expenses = db_helper.fetch_expense_summary("2099-01-02", "2099-12-31")

    assert len(expenses) == 0

def test_fetch_expense_summary_invaid_range():
    expenses = db_helper.fetch_expense_summary("2099-02-02", "2099-12-31")

    assert len(expenses) == 0