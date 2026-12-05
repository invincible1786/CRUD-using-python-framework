import sqlite3
con = sqlite3.connect("book.db")
cur = con.cursor()

# cur.execute("DROP TABLE library")
# cur.execute("DROP TABLE authors")

cur.execute("CREATE TABLE IF NOT EXISTS library(title TEXT, status Text, rating TEXT, author_id INTEGER)")
cur.execute("CREATE TABLE IF NOT EXISTS authors(author_id INTEGER, name TEXT)")

cur.execute("""
    DELETE FROM library
    WHERE rowid NOT IN (
        SELECT MIN(rowid) FROM library GROUP BY title
    )
""")

# cur.execute("CREATE UNIQUE INDEX IF NOT EXISTS idx_unique_title ON library(title)")
# cur.execute("CREATE UNIQUE INDEX IF NOT EXISTS idx_unique_name ON authors(name)")

authors = [
    (1, "Fyodor Dostoevsky"),
    (2, "Albert Camus"),
    (3, "George Orwell"),
    (4, "Friedrich Nietzsche"),
    (5, "Fredrik Backman"),
    (6, "Hermann Hesse"),
    (7, "Cal Newport"),
    (8, "Ernest Hemingway"),
    (9, "Kurt Vonnegut"),
    (10, "Isaac Asimov"),
    (11, "Andy Weir"),
    (12, "Khaled Hosseini"),
    (13, "Haruki Murakami"),
    (14, "Brandon Sanderson"),
    (15, "Agatha Christie"),
]

books = [
    # Fyodor Dostoevsky (1) - 4 books
    ("Crime and Punishment", "reading", 5, 1),
    ("The Brothers Karamazov", "wishlist", 4, 1),
    ("Notes from Underground", "done", 4, 1),
    ("The Idiot", "wishlist", 4, 1),

    # Albert Camus (2) - 4 books
    ("The Stranger", "done", 5, 2),
    ("The Myth of Sisyphus", "done", 4, 2),
    ("The Plague", "wishlist", 4, 2),
    ("The Fall", "done", 4, 2),

    # George Orwell (3) - 3 books
    ("1984", "done", 5, 3),
    ("Animal Farm", "done", 4, 3),
    ("Homage to Catalonia", "wishlist", 4, 3),

    # Friedrich Nietzsche (4) - 3 books
    ("Beyond Good and Evil", "wishlist", 4, 4),
    ("Thus Spoke Zarathustra", "wishlist", 3, 4),
    ("The Gay Science", "reading", 4, 4),

    # Fredrik Backman (5) - 3 books
    ("A Man Called Ove", "done", 5, 5),
    ("Anxious People", "done", 5, 5),
    ("Beartown", "wishlist", 4, 5),

    # Hermann Hesse (6) - 3 books
    ("Siddhartha", "done", 5, 6),
    ("Steppenwolf", "reading", 4, 6),
    ("Demian", "done", 4, 6),

    # Cal Newport (7) - 3 books
    ("Deep Work", "done", 5, 7),
    ("Digital Minimalism", "done", 4, 7),
    ("So Good They Can't Ignore You", "done", 4, 7),

    # Ernest Hemingway (8) - 3 books
    ("The Old Man and the Sea", "done", 5, 8),
    ("For Whom the Bell Tolls", "wishlist", 4, 8),
    ("A Farewell to Arms", "done", 4, 8),

    # Kurt Vonnegut (9) - 3 books
    ("Slaughterhouse-Five", "done", 4, 9),
    ("Cat's Cradle", "done", 4, 9),
    ("Breakfast of Champions", "wishlist", 3, 9),

    # Isaac Asimov (10) - 4 books
    ("Foundation", "wishlist", 4, 10),
    ("Foundation and Empire", "wishlist", 4, 10),
    ("I, Robot", "done", 5, 10),
    ("The Gods Themselves", "done", 4, 10),

    # Andy Weir (11) - 3 books
    ("Project Hail Mary", "done", 5, 11),
    ("The Martian", "done", 4, 11),
    ("Artemis", "done", 3, 11),

    # Khaled Hosseini (12) - 3 books
    ("The Kite Runner", "done", 5, 12),
    ("A Thousand Splendid Suns", "done", 5, 12),
    ("And the Mountains Echoed", "wishlist", 4, 12),

    # Haruki Murakami (13) - 4 books
    ("Norwegian Wood", "done", 4, 13),
    ("Kafka on the Shore", "reading", 5, 13),
    ("1Q84", "wishlist", 4, 13),
    ("The Wind-Up Bird Chronicle", "wishlist", 4, 13),

    # Brandon Sanderson (14) - 4 books
    ("The Way of Kings", "done", 5, 14),
    ("Words of Radiance", "reading", 5, 14),
    ("Mistborn: The Final Empire", "done", 5, 14),
    ("Elantris", "wishlist", 4, 14),

    # Agatha Christie (15) - 3 books
    ("And Then There Were None", "done", 5, 15),
    ("Murder on the Orient Express", "done", 4, 15),
    ("The Murder of Roger Ackroyd", "wishlist", 5, 15),
]

cur.executemany("INSERT OR IGNORE INTO library VALUES(?,?,?,?)", books)
cur.executemany("INSERT OR IGNORE INTO authors VALUES(?,?)", authors)

con.commit()

con.close()