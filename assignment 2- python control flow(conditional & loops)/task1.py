# task 1 : Discount rules(if, elif, else)

order_amount = int(input("amount $: "))
if order_amount >= 2000:
    discount = 15
elif order_amount >= 1500: 
    discount = 10
elif order_amount >= 1000: 
    discount = 7
else:
    discount = 0

tax = 5
discount_value = order_amount * discount / 100
total_after_discount = order_amount - discount_value
add_tax = total_after_discount * tax / 100
final_amount = total_after_discount + add_tax

print(f"You got {discount}% discount. After applying {tax}% tax, the final amount is ${final_amount}")
