class Reader:
    def __init__(self, name):
        self.name = name
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def show_books(self):
        print(self.name)

        for book in self.books:
            print(book)

r1 = Reader("Ali")

r1.add_book("Python")
r1.add_book("Django")
r1.add_book("Flask")

r1.show_books()
