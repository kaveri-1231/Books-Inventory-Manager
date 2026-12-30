from tabulate import tabulate

from inventory.data import BOOKS
from inventory.errors import (
    InventoryError,
    BookNotFoundError,
    DuplicateBookError,
    InvalidPriceError
)
from inventory.services import (
    list_books,
    get_book,
    search_books,
    add_book,
    price_stats,
    group_by_genre
)
from inventory.storage import save_books, load_books

def main_menu():
    try:
        books = load_books()
    except InventoryError as e:
        print(f"Error: {e}")
        books = BOOKS.copy()

    while True:
        print("\n===== BOOKS INVENTORY =====")
        print("1. List books")
        print("2. Get book by ID")
        print("3. Search by title")
        print("4. Add a book")
        print("5. Price stats")
        print("6. Group by genre")
        print("7. Save to file")
        print("8. Exit")

        choice = input("Choose an option: ")

        try:
            if choice == "1":
                result = list_books(books)
                print(tabulate(result, headers="keys", tablefmt="grid"))

            elif choice == "2":
                book_id = int(input("Enter book ID: "))
                result = get_book(books, book_id)
                print(tabulate([result], headers="keys", tablefmt="grid"))

            elif choice == "3":
                query = input("Enter book title: ")
                result = search_books(books, query)

                if result:
                    print(tabulate(result, headers="keys", tablefmt="grid"))
                else:
                    print("No matching books found.")

            elif choice == "4":
                title = input("Title: ")
                author = input("Author: ")
                genre = input("Genre: ")
                price = float(input("Price: "))

                result = add_book(
                    books,
                    title=title,
                    author=author,
                    genre=genre,
                    price=price
                )
                print("Book added successfully.")
                print(result)

            elif choice == "5":
                minimum, maximum, average = price_stats(books)

                stats = [
                    ["Minimum", minimum],
                    ["Maximum", maximum],
                    ["Average", round(average, 2)]
                ]
                print(tabulate(stats, headers=["Statistic", "Value"],
                               tablefmt="grid"))

            elif choice == "6":
                result = group_by_genre(books)

                for genre, titles in result.items():
                    print(f"\n{genre}:")
                    for title in titles:
                        print(f" - {title}")

            elif choice == "7":
                save_books(books)

            elif choice == "8":
                print("Session ended")
                break

            else:
                print("Invalid option. Choose 1 to 8.")

        except ValueError:
            print("Please enter a valid number.")
        except BookNotFoundError as e:
            print(f"Error: {e}")
        except DuplicateBookError as e:
            print(f"Error: {e}")
        except InvalidPriceError as e:
            print(f"Error: {e}")
        except InventoryError as e:
            print(f"Error: {e}")
        except Exception:
            print("Something went wrong.")


if __name__ == "__main__":
    main_menu()



