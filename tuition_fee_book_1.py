
students = ["Aarav", "Priya", "Rahul", "Diya",
            "Mehul", "Riya", "Karan", "Neha"]

fees = [1200, 1500, 1800, 1000, 2000, 1300, 2200, 1600]

fee_book = dict(zip(students, fees))

print("TUITION FEE BOOK")
print("-------------------------")

for name, fee in fee_book.items():
    print(name + ": ₹" + str(fee))