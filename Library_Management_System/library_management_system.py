# Build library management(oop), add book, borrow, return, store in file

class Library:
    def __init__(self, books):
        self.books = books
        
    def show_books(self):
        if not self.books:
            print("No books available")
            return
        print("Books Available....")
        for book in self.books:
            print("-",book)
            
    def borrow_books(self, book_name):
        book_name = book_name.strip().capitalize()
        if book_name in self.books:
            self.books.remove(book_name)
            print(f"{book_name} borrowed successfully")
        else:
            print("Not Available")
    
    def return_books(self, book_name):
        book_name = book_name.strip().capitalize()
        if book_name not in self.books:
            self.books.append(book_name)
            print(f"{book_name} Returned Successfully")
        else:
            print("Already Returned")
            
lib = Library(["Python", "Java", "C", "AI"])
print("Before Borrowing")
lib.show_books()

lib.borrow_books("Python")

print("\n After Borrowing: ")
lib.show_books()

lib.return_books("Python")
print("\nAfter Returning: ")
lib.show_books()
        