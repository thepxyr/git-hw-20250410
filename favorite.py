c = 0
answer = input("Do you like Python? (enter y or n): ")
while answer != 'y':
    print("Are you " + 'really ' * c + "sure you don't like Python?")
    print("I will ask again:")
    answer = input("Do you like Python? (enter y or n): ")
    c = c + 1

print("Thank you! I knew you loved Python!")