total_ops = 0

def log_op(op_name="Operation", step=1):
    global total_ops
    local_tag = f"[LOG] {op_name}"
    total_ops += step
    print(f"{local_tag} | Total Ops Executed: {total_ops}")

def fib(n):
    return n if n <= 1 else fib(n - 1) + fib(n - 2)

def fact(n):
    return 1 if n <= 1 else n * fact(n - 1)

def rec_sum(lst):
    return 0 if not lst else lst[0] + rec_sum(lst[1:])

def bin_search(lst, target, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if lst[mid] == target:
        return mid
    elif lst[mid] > target:
        return bin_search(lst, target, low, mid - 1)
    return bin_search(lst, target, mid + 1, high)

def run_pipeline(nums, discount_rate=0.10):
    non_neg = list(filter(lambda x: x >= 0, nums))
    evens = list(filter(lambda x: x % 2 == 0, non_neg))
    discounted = list(map(lambda x: round(x * (1 - discount_rate), 2), evens))
    squared = list(map(lambda x: x ** 2, evens))
    return non_neg, evens, discounted, squared

while True:
    print("\n1. Fibonacci | 2. Factorial | 3. Rec Sum & Binary Search | 4. Data Pipeline | 5. Exit")
    choice = input("Choice (1-5): ").strip()

    if choice == "1":
        n = int(input("Enter terms (n >= 0): "))
        print("Fibonacci:", [fib(i) for i in range(n)])
        log_op(op_name="Fibonacci", step=1)

    elif choice == "2":
        n = int(input("Enter non-negative integer: "))
        print("Factorial:", fact(n))
        log_op("Factorial")

    elif choice == "3":
        nums = [int(x) for x in input("Enter numbers (space-separated): ").split()]
        print("Recursive Sum:", rec_sum(nums))
        sorted_nums = sorted(nums)
        target = int(input(f"Enter target to search in {sorted_nums}: "))
        idx = bin_search(sorted_nums, target, 0, len(sorted_nums) - 1)
        print("Found at index:" if idx != -1 else "Not found.", idx if idx != -1 else "")
        log_op(op_name="Rec Sum & Binary Search")

    elif choice == "4":
        nums = [int(x) for x in input("Enter integers (include negatives): ").split()]
        non_neg, evens, discounted, squared = run_pipeline(nums, discount_rate=0.15)
        print("Non-negative :", non_neg)
        print("Evens        :", evens)
        print("Discounted   :", discounted)
        print("Squared      :", squared)
        log_op(step=1, op_name="Data Pipeline")

    elif choice == "5":
        print(f"Exiting. Total operations performed: {total_ops}")
        break

    else:
        print("Invalid choice.")
        continue