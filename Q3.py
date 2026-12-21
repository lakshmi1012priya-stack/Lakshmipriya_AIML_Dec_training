amount = float(input("Enter order amount: "))
membership = input("Are yiu a member? (Yes/No): ").lower()
if amount < 0 or amount >100000:
    print("Invalid amount. Please enter a value between 0 and 100000.")
else:
    if amount>=5000:
        discount = 15
    elif amount >=2000 and amount < 5000:
        discount = 10
    else:
        discount = 0

# Calculate discount and final amount
    discount_amount = amount * discount / 100
    final_amount = amount - discount_amount

    # Display results
    print("Original amount: Rs.", amount)
    print("Discount percentage:", discount, "%")
    print("Discount amount: Rs.", discount_amount)
    print("Final payable amount: Rs.", final_amount)

    if discount > 0:
        print("Eligibility status: Eligible for discount")
    else:
        print("Eligibility status: Not eligible for discount")
