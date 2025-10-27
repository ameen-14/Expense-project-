import json


class JsonWrite:
    data = [
        {"name": "Alice", "age": 30, "city": "New York"},
        {"name": "Bob", "age": 24, "city": "London"},
        {"name": "Charlie", "age": 35, "city": "Paris"},
    ]

    def __str__(self):
        return f"{self.data}"

    def r_read(self):
        with open("output.json", "r") as r:
            data_1 = json.load(r)
            print(data_1)

    with open("output.json", "w") as f:
        json.dump(data, f, indent=4)


js = JsonWrite()
print(js)
js.r_read()
