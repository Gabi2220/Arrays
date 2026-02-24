categories = ["Food", "Transport", "Rent", "Entertainment"]
expenses = [500, 150, 1000, 200]

max_expense = max(expenses)
index = expenses.index(max_expense)

print("Most expensive category:", categories[index])
print("Cost:", max_expense)
