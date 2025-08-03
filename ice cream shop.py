print("vanilla = 8$")
print("chocolate = 12$")
print("strawberry = 18$")
print("mint = 5$")
print("cookies and cream = 19$")

customer_1 = input("Choose your ice cream: ")
customer_2 = input("Choose your ice cream: ")
customer_3 = input("Choose your ice cream: ")


if customer_1 == "vanilla":
    price1 = 8
elif customer_1 == "chocolate":
    price1 = 12
elif customer_1 == "strawberry":
    price1 = 18
elif customer_1 == "mint":
    price1 = 5
elif customer_1 == "cookies and cream":
    price1 = 19
else:
    print("Customer 1: Flavor not found")
    price1 = 0

if customer_2 == "vanilla":
    price2 = 8
elif customer_2 == "chocolate":
    price2 = 12
elif customer_2 == "strawberry":
    price2 = 18
elif customer_2 == "mint":
    price2 = 5
elif customer_2 == "cookies and cream":
    price2 = 19
else:
    print("Customer 2: Flavor not found")
    price2 = 0

if customer_3 == "vanilla":
    price3 = 8
elif customer_3 == "chocolate":
    price3 = 12
elif customer_3 == "strawberry":
    price3 = 18
elif customer_3 == "mint":
    price3 = 5
elif customer_3 == "cookies and cream":
    price3 = 19
else:
    print("Customer 3: Flavor not found")
    price3 = 0

print("Your bill is", price1 + price2 + price3, "$")
