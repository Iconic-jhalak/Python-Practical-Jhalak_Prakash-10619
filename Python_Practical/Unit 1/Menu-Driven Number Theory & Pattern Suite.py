while True:
    print("\n1. Prime & Factors | 2. Armstrong & Palindrome | 3. GCD & LCM | 4. Pyramid | 5. Future | 6. Exit")
    choice = input("Choice (1-6): ").strip()

    if choice == "1":
        while True:
            val = input("Enter positive integer: ")
            if val.isdigit() and int(val) > 0:
                n = int(val)
                break
            print("Invalid input.")

        is_prime = n > 1
        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                is_prime = False
                break

        factors = []
        temp, d = n, 2
        while temp > 1:
            while temp % d == 0:
                factors.append(d)
                temp //= d
            d += 1

        print(f"Prime: {is_prime} | Factors: {factors}")

    elif choice == "2":
        while True:
            val = input("Enter non-negative integer: ")
            if val.isdigit():
                n = int(val)
                break
            print("Invalid input.")

        digits = len(val)
        temp, arm_sum, rev = n, 0, 0
        while temp > 0:
            digit = temp % 10
            arm_sum += digit ** digits
            rev = rev * 10 + digit
            temp //= 10

        print(f"Armstrong: {arm_sum == n} | Palindrome: {rev == n}")

    elif choice == "3":
        while True:
            v1 = input("First positive integer: ")
            v2 = input("Second positive integer: ")
            if v1.isdigit() and v2.isdigit() and int(v1) > 0 and int(v2) > 0:
                a, b = int(v1), int(v2)
                break
            print("Invalid input.")

        x, y = a, b
        while y != 0:
            x, y = y, x % y

        gcd = x
        lcm = (a * b) // gcd
        print(f"GCD: {gcd} | LCM: {lcm}")

    elif choice == "4":
        while True:
            val = input("Enter rows: ")
            if val.isdigit() and int(val) > 0:
                rows = int(val)
                break
            print("Invalid input.")

        for i in range(1, rows + 1):
            for _ in range(rows - i):
                print(" ", end="")
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif choice == "5":
        pass

    elif choice == "6":
        break

    else:
        print("Invalid choice.")
        continue