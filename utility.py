from datetime import datetime


class Utility:
    def __init__(self):
        self.exp_date = " "
        self.amt = 0

    def get_date(self):
        ans = True
        while ans == True:
            try:
                self.exp_date = datetime.strptime(
                    input("Enter Date as mm/dd/yyyy :"), "%d/%m/%Y"
                )
                ans = False
            except ValueError:
                print("invalid Date Format, enter as dd/mm/yyy ")
        return datetime.strftime(self.exp_date, "%d/%m/%Y")

    def get_amt(self):
        ans = True
        while ans == True:
            try:
                self.amt: int = int(input("Enter Amount :").strip())
                ans = False
            except ValueError:
                print("Cannnot be empty/should be a Number")
        return self.amt
