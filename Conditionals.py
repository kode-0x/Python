varOne = 5
# If-Elif-Else Statement
print("If-Elif-Else Statement")
if varOne == 1:
    print("One")
elif varOne == 2:
    print("Two")
elif varOne == 3:
    print("Three")
elif varOne == 4:
    print("Four")
elif varOne == 5:
    print("Five")
else:
    print("Not A Number Between 1 And 5")
print()

# Match-Case Statement
print("Match-Case Statement")
match(varOne):
    case 1:
        print("One")
    case 2:
        print("Two")
    case 3:
        print("Three")
    case 4:
        print("Four")
    case 5:
        print("Five")
    case _:
        print("Not A Number Between 1 And 5")