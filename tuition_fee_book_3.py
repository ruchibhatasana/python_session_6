
students = ["Aarav", "Priya", "Rahul", "Diya",
            "Mehul", "Riya", "Karan", "Neha"]

fees = [1200, 1500, 1800, 1000, 2000, 1300, 2200, 1600]

fee_book = dict(zip(students, fees))

status = ["Paid", "Pending", "Paid", "Pending",
          "Paid", "Pending", "Paid", "Pending"]

paid_status = {}

for i in range(len(students)):
    paid_status[students[i]] = status[i]

ledger = {}

for name, fee in fee_book.items():
    ledger[name] = {
        "fee": fee,
        "status": paid_status[name]
    }

print("TUITION FEE LEDGER")
print("-------------------------")

for name, details in ledger.items():
    print(name, ":", details)

pending_amount = 0
paid_count = 0

for name, details in ledger.items():
    if details["status"] == "Pending":
        pending_amount += details["fee"]

    elif details["status"] == "Paid":
        paid_count += 1

print("\nPAYMENT SUMMARY")
print("-------------------------")
print("Total Pending Amount: ₹", pending_amount)
print("Students Paid:", paid_count)