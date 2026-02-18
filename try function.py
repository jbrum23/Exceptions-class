def main():
    x = get_number("Enter a number for x: ")
    y = get_number("Enter a number for y: ")
    print("The numbers you entered for x and y are:", x, "and", y)
def get_number(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid integer.")

main()
