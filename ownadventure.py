name = input("Type your name: ")
print("Welcome", name, "to this adventure!")

answer = input("Wrong road, select a proper way? (left/right): ").lower()

if answer == "left":
    answer = input("You have Reached a river . Type 'walk' to walk around or 'swim' to swim across: ").lower()
    
    if answer == "swim":
        print("Finally, you swam across the river. ")
    elif answer == "walk":
        print("Finally, you walked around the river. ")
    else:
        print("You cannot cross the river, hahahaha! ")

elif answer == "right":
    answer = input("There is a 7 feet wall! Type 'j' to jump: ").lower()
    
    if answer == "j":
        height = input("Enter your height in feet (ex: 5.5): ")

        try:
            height = float(height)
            if height >= 5:
                print("You jumped over the wall successfully! ")
            else:
                print("You cannot cross the wall, your height is below 5 feet. Hahahaha! ")
        except ValueError:
            print("Invalid height entered!")

    else:
        print("You chose not to jump. Game over!")

else:
    print("Please select a valid option. You lose! ")
