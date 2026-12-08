items = []
amounts = []

# Ask how many expenses to log
how_many = int(input("How many expenses? "))

for number in range(how_many):
    item = input("What did you buy? ")
    amount = float(input("How much did it cost? $"))
    items.append(item)
    amounts.append(amount)

print()
print("--- Your expenses ---")
total = 0
biggest = 0
bi = ""
for i in range(len(items)):
    print(items[i], "$", amounts[i])
    total += amounts[i]
   
for a in range(len(amounts)):
    if amounts[a] > biggest:
        biggest = amounts[a]
        bi = items[a]

print("Total: $", total)
print("Biggest spend: $", biggest, "item: ", bi)

average = total / len(amounts)
print("Average spent: $", average)

if total > 20:
    print("Careful: you spent more than $20.")
elif total == 20:
    print("Nice: you spent $20.")
else:
    print("Nice: you spent $20 or less.")

