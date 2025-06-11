#magic_methods = Dunder methods (double underscore) __init__,__str__,__eq__
#                They are automatically called wby many of python's built-in operations
#                They allow developers to define or customize 
#

class Book:
    def __init__(self,title, author, num_pages):
        self.title = title
        self.author = author
        self.num_pages = num_pages

    def __str__(self):
        return f"{self.title} by {self.author} has {self.num_pages}"

    def __eq__(self, other):
        return self.title == other.title and self.author == other.author
    def __lt__(self,other):
        return self.num_pages < other.num_pages
    def __gt__(self,other):
        return self.num_pages > other.num_pages
    def __add__(self,other):
        return self.num_pages + other.num_pages
    def __contains__(self,other):
        return other in self.title or other in self.author
    def __getitem__(self,key):
        if key == "title":
            return self.title
        elif key == "author":
            return self.author
        elif key == "num_pages":
            return self.num_pages
        else:
            return "Invalid key"

    
book1 = Book("Atomic Habits","James Clear",302)
book2 = Book("Harry potter and the philosopher's stone","J.K Rowling",320)
book3 = Book("The 7 habits of highly effective people","Stephen Covey",416)





print(book2)
print(book1 == book2)
print(book1<book2)
print(book1>book2)
print(book1+book3)
print("habits" in book3)
print(book1['audio'])