from datetime import datetime


class Book:
    def __init__(self, isbn, title, author):
        if not Book.validate_isbn(isbn):
            raise ValueError("Invalid ISBN (must be 10 or 13 digits).")
        self.isbn = isbn.replace("-", "")
        self.title = title
        self.author = author
        self.available = True

    @staticmethod
    def validate_isbn(isbn):
        clean = isbn.replace("-", "")
        return clean.isdigit() and len(clean) in (10, 13)


class Member:
    def __init__(self, member_id, name, max_limit=2):
        self.member_id = member_id
        self.name = name
        self.max_limit = max_limit
        self.borrowed = []
        self.fine_balance = 0.0


class Library:
    default_loan_days = 14
    fine_per_day = 5.0

    def __init__(self):
        self.catalog = {}
        self.members = {}
        self.logs = []

    @classmethod
    def set_loan_days(cls, days):
        if days > 0:
            cls.default_loan_days = days

    def log(self, msg):
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.logs.append(f"[{ts}] {msg}")

    def add_book(self, isbn, title, author):
        try:
            book = Book(isbn, title, author)
            self.catalog[book.isbn] = book
            self.log(f"Added book '{title}' ({book.isbn})")
            print("Book added.")
        except ValueError as e:
            print("Error:", e)

    def add_member(self, member_id, name):
        self.members[member_id] = Member(member_id, name)
        self.log(f"Registered member {name} ({member_id})")

    def search(self, query):
        q = query.lower()
        results = [b for b in self.catalog.values() if q in b.title.lower() or q in b.author.lower()]
        if not results:
            print("No matching books found.")
            return
        for b in results:
            status = "Available" if b.available else "Issued"
            print(f"{b.isbn} | {b.title} by {b.author} [{status}]")

    def issue_book(self, member_id, isbn):
        member = self.members.get(member_id)
        book = self.catalog.get(isbn.replace("-", ""))
        if not member:
            print("Error: Member not found.")
        elif not book:
            print("Error: Book not found.")
        elif not book.available:
            print("Error: Book is currently unavailable.")
        elif len(member.borrowed) >= member.max_limit:
            print(f"Error: Borrowing limit ({member.max_limit}) reached.")
        else:
            book.available = False
            member.borrowed.append(book.isbn)
            self.log(f"Issued '{book.title}' to {member.name}")
            print(f"Issued '{book.title}' (Loan period: {self.default_loan_days} days).")

    def return_book(self, member_id, isbn, days_kept):
        member = self.members.get(member_id)
        clean_isbn = isbn.replace("-", "")
        book = self.catalog.get(clean_isbn)
        if not member or not book or clean_isbn not in member.borrowed:
            print("Error: Invalid return request.")
            return

        book.available = True
        member.borrowed.remove(clean_isbn)
        late_days = max(0, days_kept - self.default_loan_days)
        fine = late_days * self.fine_per_day
        member.fine_balance += fine
        self.log(f"Returned '{book.title}' by {member.name} | Fine: Rs.{fine:.2f}")
        print(f"Returned '{book.title}'. Late Fine: Rs.{fine:.2f} | Total Fine: Rs.{member.fine_balance:.2f}")


lib = Library()
lib.add_book("9780134685991", "Effective Java", "Joshua Bloch")
lib.add_book("9781491957660", "Python for Data Analysis", "Wes McKinney")
lib.add_member("M01", "Kabir")

while True:
    print("\n1. Search | 2. Issue | 3. Return | 4. Add Book | 5. Logs | 6. Exit")
    ch = input("Choice (1-6): ").strip()

    if ch == "1":
        lib.search(input("Title/Author query: "))
    elif ch == "2":
        lib.issue_book(input("Member ID: ").strip(), input("ISBN: ").strip())
    elif ch == "3":
        mid = input("Member ID: ").strip()
        isbn = input("ISBN: ").strip()
        days = int(input("Days kept: "))
        lib.return_book(mid, isbn, days)
    elif ch == "4":
        lib.add_book(input("ISBN: ").strip(), input("Title: ").strip(), input("Author: ").strip())
    elif ch == "5":
        for entry in lib.logs:
            print(entry)
    elif ch == "6":
        break
    else:
        print("Invalid choice.")