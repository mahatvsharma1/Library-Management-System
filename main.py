
from members import StudentMember, FacultyMember
from library import Library, Book, BookNotAvailableError
from analytics import (
    most_borrowed_genres,
    overdue_trend,
    monthly_fine_collection
)


def main():
    library = Library()

    # Add sample books
    library.add_book(Book(1, "Python Basics", "John", "Programming"))
    library.add_book(Book(2, "Data Science", "David", "Technology"))
    library.add_book(Book(3, "Wings of Fire", "Kalam", "Biography"))
    library.add_book(Book(4, "Machine Learning", "Tom", "Technology"))

    # Add members
    library.add_member(StudentMember(101, "Rahul"))
    library.add_member(FacultyMember(201, "Dr Sharma"))

    while True:
        print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
        print("1. Show Books")
        print("2. Search Book")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Usage Insights")
        print("6. Exit")

        choice = input("Enter choice: ")

        try:
            if choice == "1":
                for book in library.books.values():
                    status = "Available" if book.available else "Borrowed"
                    print(book.book_id, book.title, status)

            elif choice == "2":
                keyword = input("Enter title: ")
                results = library.search_title(keyword)
                for book in results:
                    print(book.book_id, book.title, book.author)
                if not results:
                    print("No books found.")

            elif choice == "3":
                member_id = int(input("Member ID: "))
                book_id = int(input("Book ID: "))
                library.borrow_book(member_id, book_id)
                print("Book borrowed successfully!")

            elif choice == "4":
                member_id = int(input("Member ID: "))
                book_id = int(input("Book ID: "))
                days = int(input("Overdue days: "))
                fine = library.return_book(member_id, book_id, days)
                print("Book returned. Fine: ₹", fine)

            elif choice == "5":
                print("Most Borrowed Genres:", most_borrowed_genres(library))
                print("Overdue Trend:", overdue_trend(library))
                print("Monthly Fine Collection:", monthly_fine_collection(library))

            elif choice == "6":
                print("Thank you!")
                break

            else:
                print("Invalid choice.")

        except BookNotAvailableError as error:
            print("Error:", error)
        except (ValueError, KeyError) as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
