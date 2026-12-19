# Python Programming Practical Assignment

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)
![Units](https://img.shields.io/badge/Units-5%20Units%20%7C%2010%20Programs-orange)

A complete, unit-wise collection of Python practical programs covering core programming fundamentals, collections, object-oriented programming, file handling, ETL pipelines, and data analysis & visualization.

---

## Assessment Scheme

| Assessment Scheme | Total Questions | Attempt Requirement | Total Marks |
| :--- | :--- | :--- | :--- |
| 5 Units × 2 Marks per Unit | 15 Programs (3 per Unit) | Any 2 Programs per Unit (10 Total) | 10 Marks (1 Mark each) |

---

## Quick Index

| Unit | Q# | Program Title | Topics Covered |
| :--- | :---: | :--- | :--- |
| **Unit 1** | 1.1 | Menu-Driven Number Theory & Pattern Suite | Data Types, Type Casting, Operators, Loops & Jump Statements |
| **Unit 1** | 1.2 | Text Forensics & Password Policy Auditor | Strings, Slicing, Methods & Conditional Logic |
| **Unit 2** | 2.1 | Modular Retail Inventory & Billing System | Lists, Sets, Dictionaries & Custom Modules |
| **Unit 2** | 2.2 | Functional Data Pipeline & Recursive Toolkit | Functions, Scope, Lambda, Map/Filter & Recursion |
| **Unit 3** | 3.2 | University Employee & Payroll System | Inheritance, Method Overriding & Polymorphism |
| **Unit 3** | 3.3 | OOP Library Management Capstone | Full OOP Application: Composition, Class/Static Methods |
| **Unit 4** | 4.1 | Multi-File Log Analyzer & Report Generator | Text File Modes (`r`/`w`/`a`), File Objects & Context Managers |
| **Unit 4** | 4.2 | Structured Data ETL Pipeline (CSV → JSON & XML) | CSV, JSON, XML & HTML File Handling |
| **Unit 5** | 5.1 | End-to-End Sales Data Cleaning & Aggregation | Series, DataFrames, Indexing, Alignment & Cleaning |
| **Unit 5** | 5.2 | Multi-Chart Student Performance Report | Pandas + Matplotlib: Bar, Pie & Histogram Charts |

---

## Suggested Repository Structure

```text
python-practical-assignment/
├── unit1/
│   ├── q1_1_number_theory_suite.py
│   └── q1_2_text_forensics_auditor.py
├── unit2/
│   ├── q2_1_retail_billing_system.py
│   └── q2_2_functional_recursive_toolkit.py
├── unit3/
│   ├── q3_2_employee_payroll_system.py
│   └── q3_3_library_management_system.py
├── unit4/
│   ├── q4_1_log_analyzer.py
│   ├── q4_2_structured_etl_pipeline.py
│   └── outputs/                  # server.log, report.txt, audit.txt, students.csv, output.json, output.xml, report.html
├── unit5/
│   ├── q5_1_sales_data_cleaning.py
│   ├── q5_2_student_performance_charts.py
│   └── charts/                   # subject_averages.png, grade_distribution.png, percentage_histogram.png
└── README.md
```

---

## Unit-Wise Detailed Breakdown

### Unit 1: Python Fundamentals, Strings & Tuples

#### 1.1 Menu-Driven Number Theory & Pattern Suite
- **Topic:** Data Types, Type Casting, Operators, Loops & Jump Statements
- **Problem Statement:** Build a multi-option console program using `while`, `for`, and `if-elif-else` that accepts numeric input (with explicit type casting and validation) to perform: (a) prime factors & prime check, (b) Armstrong & palindrome verification, (c) GCD/LCM calculation using operators, and (d) a nested-loop numeric pyramid pattern. Use `continue` to re-prompt invalid choices, `pass` as a placeholder for a future option, and `break` to exit.
- **Solution Provided:** Implements an interactive menu loop with nested input-validation loops. Performs optimized primality testing with prime factorization, single-pass Armstrong and numeric palindrome verification, Euclidean GCD/LCM computation, nested-loop pyramid printing, a `pass` placeholder option, and `break` for clean exit.

#### 1.2 Text Forensics & Password Policy Auditor
- **Topic:** Strings, Slicing, Methods & Conditional Logic
- **Problem Statement:** Accept a multi-word paragraph and a candidate password. Using string slicing and built-in string methods, generate a report showing word/sentence count, character breakdown (uppercase, lowercase, digits, special symbols, spaces), palindrome words, reversed words, and a masked preview (e.g., email/phone masking). Evaluate the password against 5 security rules (length ≥ 10, mixed case, digit, symbol, no spaces) and assign a strength score out of 5.
- **Solution Provided:** Executes a single-pass character scan for sentence and character-type counts, strips punctuation to detect palindrome words, reverses words via slicing, masks emails and phone numbers, and audits the candidate password across all 5 security rules with a pass/fail breakdown and final score out of 5.

---

### Unit 2: Python Collections, Modules & Functions

#### 2.1 Modular Retail Inventory & Billing System
- **Topic:** Lists, Sets, Dictionaries & Custom Modules
- **Problem Statement:** Split the program into a custom helper module (`billing_utils.py`) and a main driver script importing both the custom module and standard libraries (`math`, `datetime`). Maintain store inventory in nested dictionaries (`code: {name, price, stock}`), manage cart items in a list, use `set` operations to track unique purchased categories and compare against promotional items, apply tiered discounts/GST, and print a timestamped invoice.
- **Solution Provided:** Manages inventory with nested dictionaries and live stock updates, stores cart entries in a list, uses set intersection (`&`) to identify promotional hits and unique categories, applies tiered discounts (10% / 15%) and 18% GST with `math.ceil` rounding, and prints a `datetime`-stamped invoice. Available in both modular and single-file forms.

#### 2.2 Functional Data Pipeline & Recursive Toolkit
- **Topic:** Functions, Scope, Lambda, Map/Filter & Recursion
- **Problem Statement:** Create a menu-driven utility featuring: (a) recursive functions for Fibonacci sequence, factorial, and recursive list sum/binary search, (b) functions demonstrating default arguments, keyword arguments, and local vs. `global` scope tracking total operations executed, and (c) a data-transformation pipeline using `lambda`, `filter()`, and `map()` to clean negative numbers, extract evens, and compute discounted/squared values on a user-supplied list.
- **Solution Provided:** Provides recursive implementations of `fib`, `fact`, `rec_sum`, and `bin_search`; uses `log_op()` with default/keyword arguments and a `global total_ops` counter; and runs a functional pipeline chaining `filter()` and `map()` with `lambda` expressions.

---

### Unit 3: Object-Oriented Programming in Python

#### 3.2 University Employee & Payroll System
- **Topic:** Inheritance, Method Overriding & Polymorphism
- **Problem Statement:** Create a base class `Employee` with attributes (`emp_id`, `name`, `department`, `base_salary`) and methods `calculate_salary()` and `display_info()`. Derive three subclasses: `FullTimeEmployee` (adds HRA, DA, bonus), `PartTimeEmployee` (hourly rate × hours worked), and `Intern` (fixed stipend with attendance factor). Override methods appropriately, store mixed objects in a list, and generate a polymorphic monthly payroll report with total expenditure.
- **Solution Provided:** Defines `Employee` and overrides `calculate_salary()` and `display_info()` in `FullTimeEmployee`, `PartTimeEmployee`, and `Intern`. Iterates over a mixed staff list polymorphically to display each employee's pay and compute total monthly payroll expenditure.

#### 3.3 OOP Library Management Capstone
- **Topic:** Full OOP Application: Composition, Class/Static Methods
- **Problem Statement:** Develop a console-based Library System using three interacting classes: `Book` (with `@staticmethod` ISBN validator and availability status), `Member` (tracks borrowed books and fine balance), and `Library` (manages catalog, issuing, returning, and late-fine calculation using a `@classmethod` for default loan days). Include search by title/author, transaction logging, and clean error reporting for unavailable books or borrowing limits.
- **Solution Provided:** Implements `Book` (with 10/13-digit ISBN `@staticmethod` validation), `Member` (borrowing limit and fine tracking), and `Library` (composition-based catalog, `@classmethod` loan period configuration, title/author search, issue/return with late fine calculation, timestamped logs, and an interactive CLI menu).

---

### Unit 4: File Handling & Introduction to NumPy

#### 4.1 Multi-File Log Analyzer & Report Generator
- **Topic:** Text File Modes (`r`/`w`/`a`), File Objects & Context Managers
- **Problem Statement:** Generate a sample server log file (`server.log`) with at least 20 lines containing timestamps, severity levels (`INFO`, `WARNING`, `ERROR`), and messages. Using `with` statements and different file modes, parse the file to count total lines, words, characters, and each severity level; extract the top 5 most frequent words; write a formatted report to `report.txt`; and append an execution timestamp log to `audit.txt`.
- **Solution Provided:** Uses `with open(...)` in `w`, `r`, and `a` modes to generate a 20-line `server.log`, compute line/word/character/severity metrics and top 5 message words via `collections.Counter`, write `report.txt`, and append timestamped execution entries to `audit.txt`.
- **Generated Files:** `server.log`, `report.txt`, `audit.txt`

#### 4.2 Structured Data ETL Pipeline (CSV → JSON & XML)
- **Topic:** CSV, JSON, XML & HTML File Handling
- **Problem Statement:** Create a CSV file containing at least 10 student/product records (`ID`, `Name`, `Category/Branch`, `Score/Price`, `Status`). Using Python's `csv`, `json`, and `xml.etree.ElementTree` modules, read the CSV, compute summary statistics (mean, min, max, count per group), filter records meeting a threshold, and export the cleaned output simultaneously as a formatted `.json` file, a structured `.xml` file, and a styled `.html` table report.
- **Solution Provided:** Generates `students.csv` with 10 student records, reads it using `csv.DictReader`, computes summary statistics (mean, min, max, branch counts), filters records with `Score >= 75`, and exports simultaneously to JSON, indented XML, and a CSS-styled HTML table report.
- **Generated Files:** `students.csv`, `output.json`, `output.xml`, `report.html`

---

### Unit 5: Data Manipulation & Visualization using Pandas & Matplotlib

#### 5.1 End-to-End Sales Data Cleaning & Aggregation
- **Topic:** Series, DataFrames, Indexing, Alignment & Cleaning
- **Problem Statement:** Create a Pandas DataFrame of at least 15 sales transactions (`Order_ID`, `Date`, `Region`, `Category`, `Product`, `Units_Sold`, `Unit_Price`) containing intentional missing values (`NaN`) and 2 duplicate rows. Remove duplicates, impute missing values using column median/mode, compute `Total_Sales` via Series arithmetic & data alignment, filter using `loc`/`iloc`, and produce grouped summaries (`groupby` + `agg`: sum, mean, count) by Region and Category along with `describe()`.
- **Solution Provided:** Constructs a 17-row DataFrame (15 unique records + 2 duplicates + `NaN` values), deduplicates rows, imputes missing numeric values with median and categorical values with mode, computes `Total_Sales` via Series multiplication, demonstrates `loc`/`iloc` filtering, and outputs `groupby().agg()` and `describe()` summaries.

#### 5.2 Multi-Chart Student Performance Report
- **Topic:** Pandas + Matplotlib: Bar, Pie & Histogram Charts
- **Problem Statement:** Using a Pandas DataFrame of 20+ students across 5 subjects, compute subject averages, total scores, and grade categories (`A/B/C/D/F`). Generate and save three styled Matplotlib charts: (a) a colored Bar Chart comparing average marks per subject with value labels, (b) a Pie Chart displaying percentage grade distribution with an exploded top slice, and (c) a Histogram showing the distribution of overall percentages. Include legends, grids, titles, and save each as a high-DPI `.png`.
- **Solution Provided:** Creates a 20-student × 5-subject DataFrame, calculates totals, percentages, letter grades, and subject averages, and exports three 300-DPI charts with legends, grids, value labels, exploded top slice, and mean reference line.
- **Generated Files:** `subject_averages.png`, `grade_distribution.png`, `percentage_histogram.png`

---

## Getting Started

### Prerequisites
- **Python 3.9+**
- Required libraries for **Unit 5** (Units 1–4 use only the Python Standard Library):

```bash
pip install pandas numpy matplotlib
```

### Running the Programs
Clone the repository and run any script directly:

```bash
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>
python unit1/q1_1_number_theory_suite.py
```
