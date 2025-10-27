import sys
from datetime import datetime, timedelta, date
from expense_manager import JasonReadWrite
from utility import Utility

# from exp_mang import JasonReadWrite


def main():
    ans = True
    while ans == True:
        uinput = disp_menu()
        match uinput:
            case "1":
                exp = get_exp_details()
                manager = JasonReadWrite()
                manager.add_expense(exp)
                ans = True
            case "2":
                manager = JasonReadWrite()
                ans = True
                manager.view_exp()
            case "3":
                manager = JasonReadWrite()
                manager.sort_date()
                ans = True
            case "4":
                manager = JasonReadWrite()
                manager.total_exp()
            case "5":
                sys.exit()


def disp_menu():
    print(
        "-----: Menu Items :----- \n"
        "1. Add a new expense \n"
        "2. View all expenses \n"
        "3. Filter expenses by date \n"
        "4. Calculate total spending \n"
        "5. Exit "
    )
    uinput = input("Enter Option : ")
    return uinput


def get_exp_details():
    obj = Utility()
    dt = obj.get_date()
    category = input("Enter Category :")
    amt = obj.get_amt()
    desc = input("Enter Description :")
    expenses = {"Exp_Date": dt, "catg": category, "amount": amt, "desc": desc}
    return expenses


if __name__ == "__main__":
    main()
