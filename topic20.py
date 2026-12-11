# class Book:
#     def __init__(self, title, pages):
#         self.title = title
#         self.pages = pages
        
#     def __str__(self):
#         return f"{self.title} ({self.pages} pages)"
    
#     def __repr__(self):
#         return f"Book('{self.title}', {self.pages})"
    
#     def __len__(self):
#         return self.pages
    
#     def __eq__(self, other):
#         return self.title == other.title and self.pages == other.pages
    
#     def __lt__(self, other):
#         return self.pages < other.pages
    
# b1 = Book("Harry Potter", 300)
# b2 = Book("That Night", 300)
# b3 = Book("Java Basics", 450)


# print(b1)
# print(len(b1))
# print(b1 == b2)
# # print(b1 is b2)
# # print(b1 < b3)
# # print([b1, b3])
# # print(sorted([b3, b1]))

# class Movie:
#     def __init__(self, title, rating, duration):
#         self.title = title
#         self.rating = rating
#         self.duration = duration
        
#     def __str__(self):
#         return f"{self.title} ({self.rating}/10)"
    
#     def __repr__(self):
#         return f"Movie ('{self.title}', {self.rating}, {self.duration})"
    
#     def __len__(self):
#         return self.duration
    
#     def __eq__(self, other):
#         return self.title == other.title and self.duration == other.duration
    
#     def __lt__(self, other):
#         return self.rating < other.rating
    
    
# m1 = Movie("Bahubali", 10, 187)
# m2 = Movie("RRR", 9, 187)
# m3 = Movie("Kantara", 8, 148)

# print(m1)
# print(len(m1))
# print(m1 == m2)
# print(m1 < m3)
# print([m1, m3])
# print(sorted([m1, m3]))


class Inventory:
    def __init__(self):
        self.items = []
        
    def add(self, item):
        self.items.append(item)
        
    def __len__(self):
        return len(self.items)
    
    def __getitem__(self, index):
        return self.items[index]
    
    def __contains__(self, item):
        return item in self.items
    
    def __str__(self):
        return f"Inventory with {len(self.items)} items"
    
inv = Inventory()
inv.add("Pen")
inv.add("Notebook")
inv.add("Bag")

print(inv)
print(len(inv))
print(inv[0])
print("Pen" in inv, "Laptop" in inv)
for item in inv:
    print(item)