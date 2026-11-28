books_data = [
    ("978-0143128540", "The Alchemist", "Paulo Coelho", "Fiction", 3),
    ("978-0439023528", "The Hunger Games", "Suzanne Collins", "Fiction", 5),
    ("978-0307277671", "Guns, Germs, and Steel", "Jared Diamond", "History", 2)
]

#Variable assignment:
isbn = "978-0143128540"
title = "The Alchemist"
author = "Paulo Coelho"
genre = "Fiction"
copies = 3

print(isbn, title, author, genre, copies)

#Type conversion:
copies_str = str(copies)
print(copies)
print(copies_str)

#List operations:
genres = ["Fiction", "History"]
genres.append("Science")
print(genres)

#Tuple access:
second_book = books_data[1]
print(second_book[1])
print(second_book[3])

#Dictionary basics:
book_info = {
    "title": "Guns, Germs, and Steel",
    "author": "Jared Diamond",
    "genre": "History",
    "copies": 2
}

print(book_info)
print(book_info["author"])

#Set creation:
unique_genres = {"Fiction", "History"}
unique_genres.add("Biography")
print(unique_genres)