order_amounts = [1200, 2500, 800, 1750, 3000]
tax_rate = 5
total_revenue_after_discount = 0  # Initialize outside the loop

for amount in order_amounts:
    if amount >= 2000:
        discount_percent = 15
    elif amount >= 1500: 
        discount_percent = 10
    elif amount >= 1000: 
        discount_percent = 7
    else:
        discount_percent = 0

    discount_value = amount * (discount_percent / 100)
    after_discount = amount - discount_value
    
    total_revenue_after_discount += after_discount

    print(f"${amount} | {discount_percent}% discount | Final: ${after_discount}")

print("-----------------------------")
print(f"Total Revenue after discount: ${total_revenue_after_discount}")
