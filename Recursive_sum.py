def recursive_sum(n):
    # Base case: if n is a single digit, return n
    if n < 10:
        return n

    # Recursive step: last digit + sum of the remaining digits
    return (n % 10) + recursive_sum(n // 10)


# You should not need to change any code below this point
def main():
    print("This program calculates the sum of each digit entered by the user.")
    running = "y"
    while running == "y":
        n = int(input("Enter a non-negative whole number: "))
        print("The sum of digits is",recursive_sum(n))
        running = input("\nPrint another sequence? (y/N)\n").lower()
    print("Thank you for using this standard Fibonacci sequence printer!")

if __name__ == "__main__":
    main()



