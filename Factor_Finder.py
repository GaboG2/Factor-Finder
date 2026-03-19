factors = set()
user_number = int(round(float(input("Enter a number: ")), 0))

loop_configs = range(user_number, 1, -1) if user_number > 0 else range(user_number, -user_number, -1)

print("\nAll factors of " + str(user_number) + ":")

for divisor in loop_configs:
    quotient = user_number / (divisor + 1)
    #print(quotient)

    if round(quotient, 0) == quotient:
        quotient = int(quotient)
        factors.add(quotient)
        
        print(" • " + str(quotient))
    #else:
        #print("denied!")

input("\nPress [Enter] to exit.")