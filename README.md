# Online Food Ordering System
#### Video Demo: [INSERT YOUR YOUTUBE VIDEO URL HERE]
#### Author: Rahmatullah Shirzad from Kabul, Afghanistan
#### Description:

### Overview
The **Online Food Ordering System** is a command-line Python application built as my final project for Harvard's CS50's Introduction to Programming with Python (CS50P). The program simulates a restaurant point-of-sale and customer ordering terminal featuring traditional Afghan cuisine. Users can browse an interactive, formatted menu, add multiple dishes and quantities to a virtual shopping cart, calculate an itemized bill including a 5% sales tax, and save completed customer orders with timestamps into a persistent CSV record.

### Project Structure and Files
To keep the codebase modular, readable, and compliant with CS50P specifications, the project is organized into the following files inside the root directory:

* **`project.py`**: This is the main entry point of the application. It contains the `main()` function—which manages the interactive command-line menu loop and handles user input—alongside four top-level custom functions:
  * `load_menu(filename="menu.csv")`: Reads restaurant items, categories, and prices from a CSV file and returns them as a nested dictionary keyed by item ID.
  * `add_to_cart(cart, menu, item_id, quantity)`: Validates that the selected food ID exists in the menu and that the quantity is a positive integer before updating the user's cart dictionary. Raises a `ValueError` for invalid inputs.
  * `calculate_bill(cart, menu, tax_rate=0.05)`: Iterates through the items in the cart, computes the subtotal from menu prices, calculates the 5% tax, and returns a rounded tuple of `(subtotal, tax, total)`.
  * `save_order(customer_name, cart, total, filename="orders.csv")`: Validates that the customer name and cart are non-empty, generates a current timestamp using `datetime`, formats a summary of ordered items, and appends the transaction to `orders.csv` (writing column headers automatically if the file is new or empty).
* **`test_project.py`**: Contains automated unit tests executed via `pytest`. It includes four test functions—`test_load_menu()`, `test_add_to_cart()`, `test_calculate_bill()`, and `test_save_order()`—that verify normal behavior, edge cases, file handling (using `pytest`'s `tmp_path` fixture), and `ValueError` exceptions.
* **`menu.csv`**: Stores the restaurant's food catalog (`id`, `name`, `category`, and `price`), including dishes such as Kabuli Pulao, Mantu, Bolani, Ashak, Green Tea, and Firni. Storing the menu externally allows restaurant staff to update prices or add new dishes without modifying Python source code.
* **`orders.csv`**: Automatically generated when the first order is saved. It acts as a persistent transaction log recording the exact timestamp, customer name, ordered item IDs with quantities, and final bill total.
* **`requirements.txt`**: Lists the external third-party packages required to run and test the project (`tabulate` for clean grid formatting in the terminal and `pytest` for unit testing).

### Design Choices and Challenges
During development, I made several deliberate architectural decisions:

1. **Separating User Input from Core Logic**: Initially, I placed `input()` prompts directly inside helper functions like `add_to_cart()` and `save_order()`. However, I realized this prevented automated testing with `pytest` because tests would pause waiting for keyboard input. Refactoring all `input()` calls into `main()` and passing data via parameters made every core function pure, predictable, and easy to unit test.
2. **CSV Storage vs. Databases**: I considered using SQLite for storing menu items and order history, but choose CSV files instead. CSV keeps the project lightweight, requires zero database setup for anyone running the code, and allows receipts in `orders.csv` to be opened directly in spreadsheet software.
3. **Dictionary-Based Data Structures**: Representing the loaded menu as a dictionary mapped by string ID (`menu["1"]`) allowed instant $O(1)$ lookups when adding items or calculating totals, avoiding repetitive nested loops.
