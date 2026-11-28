#Read Monthly Sales Data:
store1 = [5000, 3000, 15000, 8000]
store2 = [5000, 6000, 4000, 2500]
store3 = [300, 7000, 2000, 1000]

#Calculate Total Sales for Each Store:
def calculate_total_sales(sales):
    total = 0                 
    for amount in sales:      
        total += amount       
    return total              

total1 = calculate_total_sales(store1)
total2 = calculate_total_sales(store2)
total3 = calculate_total_sales(store3)

print("Total sales for Store 1:", total1)
print("Total sales for Store 2:", total2)
print("Total sales for Store 3:", total3)

#Identify the Store with the Highest Sales:
def find_highest_sales(t1, t2, t3):
    if t1 >= t2 and t1 >=3:
        return "Store 1", t1
    elif t2 >= t1 and t2 >= t3:
        return "Store 2", t2
    else: 
        return "Store 3", t3
best_store, best_sales = find_highest_sales(total1, total2, total3)
print("Highest performing store:", best_store, "with sales of", best_sales)

#Determine Average Sales Across All Stores:
def calculate_average_sales(totals):
    return sum(totals) / len(totals)

all_totals = [total1, total2, total3]
average = calculate_average_sales(all_totals)
print("Average sales across all stores:", average)

