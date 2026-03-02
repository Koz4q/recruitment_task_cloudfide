Recruitment Task: Virtual Columns in Pandas
Project Overview

This repository contains a solution for the Support Data Engineer recruitment task. The goal was to implement a function, add_virtual_column, that dynamically calculates a new column in a pandas DataFrame based on a string-based mathematical expression.
Features

    - Dynamic Calculation: Supports addition (+), subtraction (-), and multiplication (*).

    - Strict Validation:

        Validates that all column labels (new and existing) consist only of letters and underscores.

        Validates that the mathematical "role" contains only allowed characters.

    - Error Handling: Returns an empty DataFrame if any validation fails or if the expression references missing columns.

    - Robust Parsing: Successfully handles extra spaces within the expression string .

Installation

Ensure you have pandas installed:
Bash

pip install pandas

How to Run

To run the included test suite and verify the solution:
Bash

python recruitment_task_Jakub_Kuzak.py

Implementation Logic

The core logic uses pd.eval() to interpret the string expression. This was chosen because it natively handles column mapping within DataFrames and is flexible with whitespace, satisfying the task's requirement for supporting basic operations while remaining performant.
