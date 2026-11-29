# ==========================================
# STEP 1 & 2: Variables and Data Types
# ==========================================
book_title = "The Great Gatsby"
author = "F. Scott Fitzgerald"
year_published = 1925
average_rating = 4.2
is_available = True

print("--- DATA TYPES ---")
print(type(book_title))      # <class 'str'>
print(type(year_published))  # <class 'int'>
print(type(average_rating))  # <class 'float'>
print(type(is_available))    # <class 'bool'>

# ==========================================
# STEP 3: Strings
# ==========================================
messy_title = "  the great gatsby  "
clean_title = messy_title.strip().title() 

print("\n--- STRINGS ---")
print(clean_title) 
print("gatsby" in clean_title.lower()) 
print(f"'{clean_title}' by {author} ({year_published})")

# ==========================================
# STEP 4: Lists
# ==========================================
genres = ["Fiction", "Science", "History", "Biography"]

print("\n--- LISTS ---")
print(genres[0]) 
print(genres[-1]) 
genres.append("Poetry")
print(genres) 

# ==========================================
# STEP 5: Dictionaries
# ==========================================
book_record = {
    "book_id": 101,
    "title": "The Great Gatsby",
    "author": "F. Scott Fitzgerald",
    "year": 1925,
    "available": True,
    "genres": ["Fiction", "Classic"]
}

print("\n--- DICTIONARIES ---")
print(book_record["title"]) 
print(book_record.get("isbn", "No ISBN on file")) 
book_record["publisher"] = "Scribner"

for key, value in book_record.items():
    print(f"{key}: {value}")