order_amounts = [1200, 2500, 800, 1750, 3000]

while True:
    choice = input(f"\npress '1' to Add order amount\npress '2' to show all orders\npress 'q' to quit : ")

    if choice == 'q':
        print("Goodbye!")
        break
    
    if choice == '1':
        try:
            amount_str = input("Enter order amount: ")
            amount = int(amount_str) 
            order_amounts.append(amount)
            print(f"Added ${amount}")
        except ValueError:
            print("Error: Please enter a valid integer number.")
        continue

    elif choice == '2':
        if not order_amounts:
            print("No orders recorded yet.")
            continue

        total_revenue_after_discount = 0
        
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

            # Used :.2f to keep currency looking clean (2 decimal places)
            print(f"Amount: ${amount} | Discount: {discount_percent}% | Final: ${after_discount}")

        print("----------------------------------------")
        print(f"Total Revenue: ${total_revenue_after_discount}")
        continue

    else:
        print("Invalid choice. Please select 1, 2, or q.")
        continue
