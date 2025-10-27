import json, os
from tabulate import tabulate


class JasonReadWrite:
    def __init__(self):
        self.new_data = []

    def __str__(self):
        return f"{self.new_data}"

    def add_expense(self, expense: dict):
        if os.path.exists("expenses.json"):
            try:
                with open("expenses.json", "r") as jason:
                    content = jason.read().strip()
                    if content:
                        self.new_data = json.loads(content)
                        # self.new_data.append(expense)
                    else:
                        self.new_data = []
            except FileNotFoundError:
                print("Warning: File content was invalid. Starting fresh.")
                self.new_data = []
        else:
            print("File Does Not Exist : It will be created")
            # self.new_data=[]

        self.new_data.append(expense)  # Append to the lst
        # write to the File
        with open("expenses.json", "w") as write:
            json.dump(self.new_data, write, indent=4)
        # print("Expense added:", expense)
        # print("current Expenses :", self.new_data)

    def view_exp(self):
        with open("expenses.json", "r") as fr:
            content = fr.read().strip()
            self.new_data = json.loads(content)
        print(tabulate(self.new_data, headers="keys", tablefmt="fancy_grid"))

    def sort_date(self):
        with open("expenses.json", "r") as fr:
            content = fr.read().strip()
            self.new_data = json.loads(content)
            temp = []
        for exp in sorted(self.new_data, key=lambda n: n["Exp_Date"]):
            temp.append(exp)
        print(tabulate(temp, headers="keys", tablefmt="fancy_grid"))

    def total_exp(self):
        with open("expenses.json", "r") as fr:
            content = fr.read().strip()
            self.new_data = json.loads(content)
        total = 0
        for exp in self.new_data:
            total += int(exp["amount"])
        print(f"total Expenses : {total}")
