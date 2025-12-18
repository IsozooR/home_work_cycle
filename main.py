try:
    number = int(input("Enter a positive number: "))

    while number >= 0:
        print(number)
        number -= 1

except ValueError:
    print("Please enter a correct value")
finally:
    print("That's all folks!")