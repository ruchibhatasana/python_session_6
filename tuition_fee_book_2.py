
students = ["Aarav", "Priya", "Rahul", "Diya",
            "Mehul", "Riya", "Karan", "Neha"]

fees = [1200, 1500, 1800, 1000, 2000, 1300, 2200, 1600]

fee_book = dict(zip(students, fees))

print("TUITION FEE BOOK")
print("-------------------------")

for name, fee in fee_book.items():
    print(name + ": ₹" + str(fee))

status = ["Paid", "Pending", "Paid", "Pending",
          "Paid", "Pending", "Paid", "Pending"]

paid_status = {}

for i in range(len(students)):
    paid_status[students[i]] = status[i]

print("\nPENDING STUDENTS")
print("-------------------------")

for name, payment in paid_status.items():
    if payment == "Pending":
        print(name)