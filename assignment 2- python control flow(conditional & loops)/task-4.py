daily = [200, 150, 0, 400, 50, -1, 300]
total_sales = 0

for sale in daily:
    if sale == -1:
        print("Corrupted data found. Stopping process.")
        break  

    elif sale == 0:
        continue

    total_sales += sale
    print(f"daily sale ${sale}. total sales: ${total_sales}")

print(f"Total sale is: ${total_sales}")
