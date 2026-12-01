food_orders = []

for i in range(5): 
  i += 1 
  food_order = str(input(f"Enter order {i}: "))
  food_orders.append(food_order)

new_food_orders = food_orders.copy()
print()
print("Original Orders: ")  
print(food_orders)
print()

food_order = str(input("Enter additional order: "))
new_food_orders.append(food_order)
print("Updated Order: ")
print(new_food_orders)
print()

food_order_prio = str(input("Enter priority order: "))
new_food_orders.insert(0, food_order_prio)
print("Updated Orders: ")
print(new_food_orders)
print()

search_order = str(input("Search for an order: "))
search_for_order = new_food_orders.count(search_order)
if search_for_order > 0:
  print(f"Number of Occurences: {search_for_order}")
  first_index = new_food_orders.index(search_order)
  print(f"First Index: {first_index}")
else: 
  print("Order Not Found")
print()

cancel_order = str(input("Enter order to cancel: "))
if cancel_order in new_food_orders:
  new_food_orders.remove(cancel_order)
  print(f"Updated Orders: {new_food_orders}")
else: 
  print("Order Not Found")
print()

popped_order = new_food_orders.pop()
print(f"Last Order Removed: {popped_order}")
print()

print("===== FINAL ORDER REPORT =====")
new_food_orders.sort()
print(f"Orders: {new_food_orders}")
quantity_orders = len(new_food_orders)

print(f"Total Remaining Orders: {quantity_orders}")
