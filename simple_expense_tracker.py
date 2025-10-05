#My Simple Expense 
# TrackerName: Yuvraj
#Date: 5 October

categories = []
amounts = []
while True:
    cat = input("Type the category (or 'done' to stop): ")
    if cat == 'done':
        break
    amt = float(input("Type the amount: "))
    categories.append(cat)
    amounts.append(amt)
#Show all the things entered by the user.
print("Expenses entered:")
print("--------------")
for i in range(len(categories)):
    print("Category:", categories[i], 
          "| Amount:", amounts[i])
# calculate and show Total and averages
total=sum(amounts)
if len(amounts) > 0:
    average = total / len(amounts)
else:
    average = 0
print("----------------")

print("Total Expense:", total)
print("Average Expense:", average)
#Bonus - Save Expenses to a File 
#Ask if the user wants to save
#Save all categories and amounts to a text file
save = input("Do you want to save to file? (yes/no): ")
if save == 'yes':
    with open('simple_expenses.txt', 'w') as f:
        f.write("Category,Amount")
        for i in range(len(categories)):
            f.write(f"{categories[i]},{amounts[i]}")
    print("Saved to 'simple_expenses.txt'")