import csv


books = []

# Open the file and read it
with open("books.csv", "r", encoding="utf-8") as file:
    # DictReader turns each row into a dictionary automatically!
    reader = csv.DictReader(file)
    
    for row in reader:
        books.append(row)

print(f"Loaded {len(books)} books.")

# Let's look at the first book
first_book = books[0]
print("\nFirst Book Data:")
print(first_book)

# 🚨 THE DATA ENGINEER TRAP 🚨
# CSV files only contain strings. 
# Notice how the year and book_id are printed with quotes around them (strings)? 
# We have to cast them to integers before we can do math or insert into a database.
print("\nChecking data types:")
print(f"Year type before casting: {type(first_book['year'])}")

# Let's cast it
first_book['year'] = int(first_book['year'])
first_book['book_id'] = int(first_book['book_id'])

print(f"Year type after casting: {type(first_book['year'])}")
print(f"Book ID after casting: {type(first_book['book_id'])}")