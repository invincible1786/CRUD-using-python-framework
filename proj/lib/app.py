# # 2 pages - one for adding books via a form
# # another page which will display all the books  

# # sql database
# # page 1 toh bass retreieve and name
# # page 2 - form - access and edit that database

# import sqlite3
# from flask import Flask, render_template, request, redirect

# app = Flask(__name__)

# def get_db():
#     con = sqlite3.connect("book.db")
#     con.row_factory = sqlite3.Row
#     return con

# @app.route("/")
# def index():
#     con = get_db()
#     books = con.execute("SELECT rowid, title, status, rating FROM library").fetchall()
#     con.close()
#     return render_template("index.html", books=books)

# @app.route("/authors", methods=["GET"])
# def get_authors():
#     con = get_db()
#     table = con.execute(
#         """
#             SELECT 
#                 authors.name,
#                 library.title
#             FROM 
#                 authors
#                 LEFT JOIN library ON authors.author_id == library.author_id
#             ORDER BY
#                 authors.name, library.title
#         """).fetchall()

#     con.close()
#     auths = {}

#     for row in table:
#         name = row["name"]
#         title = row["title"]

#         if name not in auths:
#             auths[name] = []

#         if title:
#             auths[name].append(title)
    
#     return render_template("authors.html", auths=auths)
    

# @app.route("/search", methods=["GET"])
# def find_book():
#     query = request.args.get("find", "").strip()
#     if not query:
#         return redirect("/")
#     if query:
#         con = get_db()
#         books = con.execute("SELECT rowid, title, status, rating FROM library").fetchall()
#         similar = []
#         similar = con.execute("SELECT rowid, title, status, rating FROM library WHERE title LIKE ?", (f"%{query}%",)).fetchall()
#         con.close()
#     return render_template("index.html", similar=similar, books=books)
    

# @app.route("/add", methods=["POST"])
# def add_book():
#     title = request.form.get("title", "").strip()
#     status = request.form.get("status", "").strip()
#     rating = request.form.get("rating", "").strip()
#     if title and status and rating:
#         con = get_db()
#         con.execute("INSERT OR IGNORE INTO library(title, status, rating) VALUES (?,?,?)", (title,status,rating))
#         con.commit()
#         con.close()
#     return redirect("/")

# @app.route("/delete/<int:book_id>", methods=["POST"])
# def delete_book(book_id):
#     con = get_db()
#     con.execute("DELETE FROM library WHERE rowid = ?", (book_id,))
#     con.commit()
#     con.close()
#     return redirect("/")

# if __name__ == "__main__":
#     app.run(debug=True)