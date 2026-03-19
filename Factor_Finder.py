factors = set()
n = int(abs(round(float(input("Enter a number: ")), 0)))

print(f"\nAll factors of {n}:")

for divisor in range(n, -1, -1):
    quotient = n / (divisor + 1)
    #print(quotient)

    if round(quotient, 0) == quotient:
        quotient = int(quotient)
        factors.add(quotient)
        
        print(f" > {quotient}")

input("\nPress [Enter] to exit.")