import os
from backend.database.database import init_db, add_problem, get_problem
from backend.algorithms.greedy import greedy_knapsack
from backend.algorithms.dynamic_programming import dp_knapsack
from backend.algorithms.backtracking import backtracking_knapsack
from backend.algorithms.branch_and_bound import branch_and_bound_knapsack
from backend.problems.knapsack.knapsack_loader import load_from_db

# Map algorithm names to their functions
ALGORITHMS = {
    'Greedy': greedy_knapsack,
    'Dynamic Programming': dp_knapsack,
    'Backtracking': backtracking_knapsack,
    'Branch and Bound': branch_and_bound_knapsack
}

def setup_problems():
    # Problem 1: Standard case
    items1 = [
        {'value': 10, 'weight': 20}, {'value': 30, 'weight': 50}, {'value': 25, 'weight': 30},
        {'value': 50, 'weight': 70}, {'value': 45, 'weight': 40}, {'value': 35, 'weight': 60},
        {'value': 5, 'weight': 15}, {'value': 60, 'weight': 25}, {'value': 20, 'weight': 55},
        {'value': 70, 'weight': 65}, {'value': 15, 'weight': 10}, {'value': 40, 'weight': 30}
    ]
    add_problem(150, items1)

    # Problem 2: Greedy algorithm might fail here
    items2 = [
        {'value': 60, 'weight': 10}, {'value': 100, 'weight': 20}, {'value': 120, 'weight': 30}
    ]
    add_problem(50, items2)

    # Problem 3: Small number of items
    items3 = [
        {'value': 10, 'weight': 5}, {'value': 40, 'weight': 4}, {'value': 30, 'weight': 6},
        {'value': 50, 'weight': 3}
    ]
    add_problem(10, items3)

    # Problem 4: All items have the same weight
    items4 = [
        {'value': 10, 'weight': 10}, {'value': 20, 'weight': 10}, {'value': 30, 'weight': 10},
        {'value': 40, 'weight': 10}, {'value': 50, 'weight': 10}
    ]
    add_problem(30, items4)

    # Problem 5: All items have the same value
    items5 = [
        {'value': 20, 'weight': 10}, {'value': 20, 'weight': 20}, {'value': 20, 'weight': 30},
        {'value': 20, 'weight': 40}, {'value': 20, 'weight': 50}
    ]
    add_problem(100, items5)

    # Problem 6: Items with high value also have high weight
    items6 = [
        {'value': 10, 'weight': 10}, {'value': 20, 'weight': 20}, {'value': 30, 'weight': 30},
        {'value': 40, 'weight': 40}, {'value': 50, 'weight': 50}
    ]
    add_problem(100, items6)

    # Problem 7: A large number of items
    items7 = [
        {'value': 1, 'weight': 1}, {'value': 2, 'weight': 2}, {'value': 3, 'weight': 3},
        {'value': 4, 'weight': 4}, {'value': 5, 'weight': 5}, {'value': 6, 'weight': 6},
        {'value': 7, 'weight': 7}, {'value': 8, 'weight': 8}, {'value': 9, 'weight': 9},
        {'value': 10, 'weight': 10}, {'value': 11, 'weight': 11}, {'value': 12, 'weight': 12},
        {'value': 13, 'weight': 13}, {'value': 14, 'weight': 14}, {'value': 15, 'weight': 15}
    ]
    add_problem(70, items7)

    # Problem 8: Capacity is very small
    items8 = [
        {'value': 100, 'weight': 10}, {'value': 200, 'weight': 20}, {'value': 300, 'weight': 30}
    ]
    add_problem(5, items8)

    # Problem 9: Capacity is very large (all items can fit)
    items9 = [
        {'value': 10, 'weight': 10}, {'value': 20, 'weight': 20}, {'value': 30, 'weight': 30}
    ]
    add_problem(100, items9)

    # Problem 10: A mix of items
    items10 = [
        {'value': 50, 'weight': 10}, {'value': 40, 'weight': 40}, {'value': 30, 'weight': 30},
        {'value': 20, 'weight': 20}, {'value': 10, 'weight': 5}
    ]
    add_problem(60, items10)

def main():
    # Initialize a clean database
    if os.path.exists("knapsack_problems.db"):
        os.remove("knapsack_problems.db")
    init_db()
    setup_problems()

    results = {}

    for problem_id in range(1, 11):
        problem_data = get_problem(problem_id)
        problem = load_from_db(problem_data)
        results[problem_id] = {
            'problem': problem_data,
            'solutions': {}
        }
        for algo_name, algo_func in ALGORITHMS.items():
            solution, value = algo_func(problem)
            results[problem_id]['solutions'][algo_name] = {
                'solution': solution,
                'value': value
            }

    with open("INPUT_OUTPUT.md", "w") as f:
        f.write("# Knapsack Problem - Inputs and Outputs\n\n")
        for problem_id, data in results.items():
            f.write(f"## Problem {problem_id}\n\n")
            f.write(f"**Capacity:** {data['problem']['capacity']}\n\n")
            f.write("**Items:**\n")
            for item in data['problem']['items']:
                f.write(f"- Value: {item['value']}, Weight: {item['weight']}\n")
            f.write("\n**Solutions:**\n\n")
            for algo_name, result in data['solutions'].items():
                f.write(f"### {algo_name}\n")
                f.write(f"- **Total Value:** {result['value']}\n")
                f.write(f"- **Items Included (by index):** {', '.join(str(i) for i, x in enumerate(result['solution']) if x)}\n\n")

if __name__ == "__main__":
    main()
