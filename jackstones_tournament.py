print("===== Jackstones Tournament Score Management System =====")
print()
print("1) Display Scores")
print("2) Add Scores")
print("3) Insert Score")
print("4) Remove Score")
print("5) Remove Last Score")
print("6) Search Score")
print("7) Generate Statistics")
print("8) Sort Scores")
print("9) Reverse Scores")
print("10) Clear Scores")
print("11) Restore Original Scores")
print("12) Exit")
print()

scores = []

for i in range(5): 
  i += 1
  score = int(input(f"Enter Score {i}: "))
  scores.append(score)
  
print(f"Original Population Counts: ")
print(scores)
print()
backup = scores.copy()
new_scores = scores.copy()
print("Backup Successfully Created")
  
while True:
  print()
  choice = int(input("Enter your choice: "))
  
  if choice == 1: 
    print(f"Current Scores: {new_scores}")
    
  elif choice == 2:
    add_score = int(input("Enter score to add: "))
    if add_score <= 10:
      new_scores.append(add_score)
      print(f"Updated Scores: {new_scores}")
    else: 
      print("Invalid score! Enter a score from 0 to 10.")
      add_score = int(input("Enter score to add: "))
      new_scores.append(add_score)
      print(f"Updated Scores: {new_scores}")
      
  elif choice == 3: 
    add_score = int(input("Enter score to add: "))
    index = int(input("Enter index number: "))
    new_scores.insert(index, add_score)
    print(f"Updated Scores: {new_scores}")

  elif choice == 4: 
    delete_score = int(input("Enter score to delete: "))
    if delete_score in backup: 
      new_scores.remove(delete_score)
      print(f"Updated Scores: {new_scores}")
    else: 
      print("Score Not Found!")

  elif choice == 5: 
    popped_new_scores = new_scores.pop()
    print(f"Last Score Deleted: {popped_new_scores}")

  elif choice == 6: 
    search_score = int(input("Enter score to search: "))
    search_for_score = new_scores.count(search_score)
    if search_for_score > 0:
      print(f"Number of Occurences: {search_for_score}")
      first_index = new_scores.index(search_score)
      print(f"First Index: {first_index}")
    else: 
      print("Score Not Found")

  elif choice == 7: 
    print("===== SCORE STATISTICS =====")
    print(f"Scores: {new_scores}")

    quantity = len(new_scores)
    print(f"Number of Scores: {quantity}")    

    total = sum(new_scores)
    print(f"Total Score: {total}")

    ave = sum(new_scores)/len(new_scores)
    print(f"Average Score: {ave:.2f}")

    highest = max(new_scores)
    print(f"Highest Score {highest}")

    lowest = min(new_scores)
    print(f"Lowest Score: {lowest}")
      
  elif choice == 8: 
      print("[A] Ascending")
      print("[D] Descending")
      sort_choice = str(input("Enter sorting order: "))
      if sort_choice.lower() == "a": 
          new_scores.sort()
          print(f"Sorted Scores: {new_scores}")
      else: 
          new_scores.sort(reverse = True)
          print(f"Sorted Scores: {descend}")
      
  elif choice == 9: 
      new_scores.reverse()
      print(f"Reversed Scores: {new_scores}")

  elif choice == 10: 
      new_scores.clear()
      print("All scores have been cleared.")
      print(f"Current Scores: {new_scores}")

  elif choice == 11: 
      print("Original scores successfully restored.")
      print(f"Current Scores: {backup}")

  else: 
      print("Thank you for using the system!")
      break
