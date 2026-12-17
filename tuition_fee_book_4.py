
def lists_to_dict(keys, values):

    if len(keys) != len(values):
        print("Lists differ in length")
        return {}

    result = {}

    for i in range(len(keys)):
        result[keys[i]] = values[i]

    return result

students = ["Aarav", "Priya", "Rahul", "Diya",
            "Mehul", "Riya", "Karan", "Neha"]

fees = [1200, 1500, 1800, 1000, 2000, 1300, 2200, 1600]

status = ["Paid", "Pending", "Paid", "Pending",
          "Paid", "Pending", "Paid", "Pending"]

fee_book = lists_to_dict(students, fees)

paid_status = lists_to_dict(students, status)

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

print("\nTEST 1: Equal Length")

test_result1 = lists_to_dict(students, fees)
print(test_result1)

print("\nTEST 2: Different Length")

test_result2 = lists_to_dict(students, fees[:7])
print(test_result2)


# OUTPUT:
#
# TUITION FEE LEDGER
# -------------------------
# Aarav : {'fee': 1200, 'status': 'Paid'}
# Priya : {'fee': 1500, 'status': 'Pending'}
# Rahul : {'fee': 1800, 'status': 'Paid'}
# Diya : {'fee': 1000, 'status': 'Pending'}
# Mehul : {'fee': 2000, 'status': 'Paid'}
# Riya : {'fee': 1300, 'status': 'Pending'}
# Karan : {'fee': 2200, 'status': 'Paid'}
# Neha : {'fee': 1600, 'status': 'Pending'}
#
# PAYMENT SUMMARY
# -------------------------
# Total Pending Amount: ₹ 5400
# Students Paid: 4
#
# TEST 1: Equal Length
# {'Aarav': 1200, 'Priya': 1500, 'Rahul': 1800,
#  'Diya': 1000, 'Mehul': 2000, 'Riya': 1300,
#  'Karan': 2200, 'Neha': 1600}
#
# TEST 2: Different Length
# Lists differ in length
# {}