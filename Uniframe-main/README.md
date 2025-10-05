# Knapsack Problem Solver

This project is a web-based application for solving the knapsack problem using different algorithms. It provides a simple interface to compare the results of different algorithms.

## Getting Started

Before you begin, it's important to understand the project structure. After unzipping the downloaded file, you will have a folder structure like this:

```
Uniframe-main/
├── Uniframe-main/
│   ├── backend/
│   ├── frontend/
│   ├── knapsack_problems.db
│   ├── README.md
│   └── requirements.txt
└── ...
```

All the commands in the following instructions should be run from the **inner** `Uniframe-main` directory, the one that contains the `backend` and `frontend` folders.

## Installation

To run this project, you need to have Python and pip installed.

1.  **Download and Unzip:**
    Download and unzip the project folder.

2.  **Install Python:**
    If you don't have Python installed, you can download it from [python.org](https://www.python.org/downloads/).

3.  **Install Dependencies:**
    Open a terminal or command prompt and navigate to the **inner** `Uniframe-main` directory. Then, run the following command to install the required Python packages:

    ```bash
    pip install flask flask-cors
    ```

## Running the Application

To run the application, you need to start the backend server and then access the application in your web browser.

1.  **Navigate to the Correct Directory:**
    Open a terminal or command prompt. After downloading and unzipping the project, you will have a folder named `Uniframe-main`. You need to navigate into the **inner** `Uniframe-main` folder.

    Use the `cd` command to change your directory. The exact command will depend on where you downloaded and unzipped the file. For example, if it's in your `Downloads` folder, the command would be:

    ```bash
    cd Downloads\Uniframe-main\Uniframe-main
    ```

2.  **Start the Backend Server:**
    Once you are in the correct directory, run the following command:

    ```bash
    python -m backend.api
    ```

    This will start the Flask development server.

3.  **Access the Application:**
    Open your web browser and go to:

    [http://127.0.0.1:5000/](http://127.0.0.1:5000/)
