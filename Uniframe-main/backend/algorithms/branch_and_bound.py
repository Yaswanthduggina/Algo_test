import collections

Node = collections.namedtuple('Node', ['level', 'profit', 'weight', 'bound', 'solution'])

def calculate_bound(node, capacity, items, num_items):
    if node.weight >= capacity:
        return 0
    
    bound_value = node.profit
    current_weight = node.weight
    level = node.level + 1
    
    while level < num_items and current_weight + items[level].weight <= capacity:
        current_weight += items[level].weight
        bound_value += items[level].value
        level += 1
    
    if level < num_items:
        bound_value += (capacity - current_weight) * (items[level].value / items[level].weight)
        
    return bound_value

def branch_and_bound_knapsack(problem):
    num_items = problem.num_items
    capacity = problem.capacity
    
    # Sort items by value-to-weight ratio in descending order
    sorted_items = sorted(problem.items, key=lambda i: i.value / i.weight, reverse=True)
    
    queue = collections.deque()
    
    # The initial solution is all zeros
    initial_solution = [0] * num_items
    
    # The root node has level -1, zero profit and weight, and an initial solution
    root = Node(level=-1, profit=0, weight=0, bound=0, solution=initial_solution)
    root = root._replace(bound=calculate_bound(root, capacity, sorted_items, num_items))
    
    queue.append(root)
    
    max_profit = 0
    best_solution = initial_solution
    
    while queue:
        node = queue.popleft()
        
        if node.bound > max_profit:
            level = node.level + 1
            
            if level < num_items:
                # Create a new solution for the next level
                next_solution = list(node.solution)
                
                # --- Node with the next item included ---
                item = sorted_items[level]
                
                if node.weight + item.weight <= capacity:
                    # Mark the item as included in the solution
                    next_solution[item.id] = 1
                    
                    # Create the child node with the item included
                    child_with_item = Node(
                        level=level,
                        profit=node.profit + item.value,
                        weight=node.weight + item.weight,
                        bound=0,
                        solution=next_solution
                    )
                    
                    # Update the max profit if this is a better solution
                    if child_with_item.profit > max_profit:
                        max_profit = child_with_item.profit
                        best_solution = list(child_with_item.solution)
                    
                    # Calculate the bound and add to the queue if promising
                    child_with_item = child_with_item._replace(
                        bound=calculate_bound(child_with_item, capacity, sorted_items, num_items)
                    )
                    
                    if child_with_item.bound > max_profit:
                        queue.append(child_with_item)

                # --- Node without the next item ---
                # The item is not included, so the solution remains the same as the parent
                child_without_item = Node(
                    level=level,
                    profit=node.profit,
                    weight=node.weight,
                    bound=calculate_bound(node, capacity, sorted_items, num_items),
                    solution=list(node.solution) # Pass the parent's solution
                )
                
                # Add to the queue if promising
                if child_without_item.bound > max_profit:
                    queue.append(child_without_item)
                    
    return best_solution, max_profit
