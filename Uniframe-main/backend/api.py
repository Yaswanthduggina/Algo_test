import time
from flask import Flask, jsonify, request, send_from_directory

# The following line configures Flask to serve files from the 'frontend' folder
# This makes your HTML, CSS, and JS files available to the browser.
app = Flask(__name__, static_folder='../frontend')

# Your existing imports for algorithms and database
from .database.database import get_problem, get_all_problem_ids, init_db, add_problem
from .problems.knapsack.knapsack_model import KnapsackProblem, KnapsackItem
from .problems.knapsack.knapsack_loader import load_from_db
from .algorithms.greedy import greedy_knapsack
from .algorithms.dynamic_programming import dp_knapsack
from .algorithms.backtracking import backtracking_knapsack
from .algorithms.branch_and_bound import branch_and_bound_knapsack

# Map algorithm names to their functions
ALGORITHMS = {
    'greedy': greedy_knapsack,
    'dp': dp_knapsack,
    'backtracking': backtracking_knapsack,
    'branch_and_bound': branch_and_bound_knapsack
}

# Simple helper function to run an algorithm and time it
def run_algorithm(algorithm_func, problem_data):
    problem = load_from_db(problem_data)
    start_time = time.time()
    solution, value = algorithm_func(problem)
    runtime = time.time() - start_time
    return solution, value, runtime

# NEW ROUTE: This serves the index.html file for the main URL.
@app.route('/')
def serve_index():
    return send_from_directory(app.static_folder, 'index.html')

# This route serves the other static files (CSS and JS)
@app.route('/<path:filename>')
def serve_static(filename):
    return send_from_directory(app.static_folder, filename)

@app.route('/api/problems', methods=['GET'])
def list_problems():
    """Returns a list of all available problem IDs."""
    problem_ids = get_all_problem_ids()
    return jsonify(problem_ids)

@app.route('/api/run_algorithm', methods=['POST'])
def run_algorithm_api():
    """Runs a specified algorithm on a specified problem."""
    data = request.get_json()
    problem_id = data.get('problemId')
    algorithm_name = data.get('algorithm')
    
    if not problem_id or not algorithm_name:
        return jsonify({"error": "Missing problem ID or algorithm name"}), 400
    
    if algorithm_name not in ALGORITHMS:
        return jsonify({"error": "Invalid algorithm name"}), 400
        
    problem_data = get_problem(problem_id)
    if not problem_data:
        return jsonify({"error": "Problem not found"}), 404
        
    solution, value, runtime = run_algorithm(ALGORITHMS[algorithm_name], problem_data)
    
    return jsonify({
        "solution": solution,
        "totalValue": value,
        "runtime": f"{runtime:.6f}"
    })

# Run this to initialize the database and add a sample problem
# You can comment this out after the first run
def setup_initial_data():
    init_db()

    # Problem 1: Standard case
    items1 = [
        {'value': 10, 'weight': 20},
        {'value': 30, 'weight': 50},
        {'value': 25, 'weight': 30},
        {'value': 50, 'weight': 70},
        {'value': 45, 'weight': 40},
        {'value': 35, 'weight': 60},
        {'value': 5, 'weight': 15},
        {'value': 60, 'weight': 25},
        {'value': 20, 'weight': 55},
        {'value': 70, 'weight': 65},
        {'value': 15, 'weight': 10},
        {'value': 40, 'weight': 30}
    ]
    add_problem(150, items1)

    # Problem 2: Greedy algorithm might fail here
    items2 = [
        {'value': 60, 'weight': 10},
        {'value': 100, 'weight': 20},
        {'value': 120, 'weight': 30}
    ]
    add_problem(50, items2)

    # Problem 3: Small number of items
    items3 = [
        {'value': 10, 'weight': 5},
        {'value': 40, 'weight': 4},
        {'value': 30, 'weight': 6},
        {'value': 50, 'weight': 3}
    ]
    add_problem(10, items3)

    # Problem 4: All items have the same weight
    items4 = [
        {'value': 10, 'weight': 10},
        {'value': 20, 'weight': 10},
        {'value': 30, 'weight': 10},
        {'value': 40, 'weight': 10},
        {'value': 50, 'weight': 10}
    ]
    add_problem(30, items4)

    # Problem 5: All items have the same value
    items5 = [
        {'value': 20, 'weight': 10},
        {'value': 20, 'weight': 20},
        {'value': 20, 'weight': 30},
        {'value': 20, 'weight': 40},
        {'value': 20, 'weight': 50}
    ]
    add_problem(100, items5)

    # Problem 6: Items with high value also have high weight
    items6 = [
        {'value': 10, 'weight': 10},
        {'value': 20, 'weight': 20},
        {'value': 30, 'weight': 30},
        {'value': 40, 'weight': 40},
        {'value': 50, 'weight': 50}
    ]
    add_problem(100, items6)

    # Problem 7: A large number of items
    items7 = [
        {'value': 1, 'weight': 1},
        {'value': 2, 'weight': 2},
        {'value': 3, 'weight': 3},
        {'value': 4, 'weight': 4},
        {'value': 5, 'weight': 5},
        {'value': 6, 'weight': 6},
        {'value': 7, 'weight': 7},
        {'value': 8, 'weight': 8},
        {'value': 9, 'weight': 9},
        {'value': 10, 'weight': 10},
        {'value': 11, 'weight': 11},
        {'value': 12, 'weight': 12},
        {'value': 13, 'weight': 13},
        {'value': 14, 'weight': 14},
        {'value': 15, 'weight': 15}
    ]
    add_problem(70, items7)

    # Problem 8: Capacity is very small
    items8 = [
        {'value': 100, 'weight': 10},
        {'value': 200, 'weight': 20},
        {'value': 300, 'weight': 30}
    ]
    add_problem(5, items8)

    # Problem 9: Capacity is very large (all items can fit)
    items9 = [
        {'value': 10, 'weight': 10},
        {'value': 20, 'weight': 20},
        {'value': 30, 'weight': 30}
    ]
    add_problem(100, items9)

    # Problem 10: A mix of items
    items10 = [
        {'value': 50, 'weight': 10},
        {'value': 40, 'weight': 40},
        {'value': 30, 'weight': 30},
        {'value': 20, 'weight': 20},
        {'value': 10, 'weight': 5}
    ]
    add_problem(60, items10)

if __name__ == '__main__':
    setup_initial_data()
    app.run(debug=True)

