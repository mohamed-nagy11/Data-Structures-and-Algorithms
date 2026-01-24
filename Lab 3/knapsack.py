def fractional_knapsack(values, weights, max_capacity):
    items = []
    
    for i in range(len(values)):
        ratio = values[i] / weights[i]
        items.append((i, values[i], weights[i], ratio))
    
    items.sort(key=lambda x: x[3], reverse=True)
    
    total_value = 0
    remaining_capacity = max_capacity
    selected_items = [] # (index, fraction)
    
    for index, value, weight, ratio in items:
        if remaining_capacity <= 0:
            break
        
        if remaining_capacity >= weight:
            total_value += value
            remaining_capacity -= weight
            selected_items.append((index, 1))
        else:
            fraction = remaining_capacity / weight
            total_value += value * fraction
            selected_items.append((index, fraction))
            remaining_capacity = 0
            
    return total_value, selected_items




values = [5, 10, 15, 7, 8, 9, 4]
weights = [1, 3, 5, 4, 1, 3, 2]
max_capacity = 15

total_value, selected_items = fractional_knapsack(values, weights, max_capacity)
print(f"Total value: {total_value}")
print(f"Selected items (index, fraction): {selected_items}")
