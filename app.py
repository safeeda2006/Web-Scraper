from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)
DB = "news.db"

def query(sql, args=()):
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    rows = conn.execute(sql, args).fetchall()
    conn.close()
    return rows

@app.route("/")
def index():
    search = request.args.get("q", "").strip()
    page = max(1, int(request.args.get("page", 1)))
    per_page = 20
    offset = (page - 1) * per_page

    if search:
        articles = query(
            "SELECT * FROM articles WHERE title LIKE ? ORDER BY id DESC LIMIT ? OFFSET ?",
            (f"%{search}%", per_page, offset)
        )
        total = query("SELECT COUNT(*) as c FROM articles WHERE title LIKE ?", (f"%{search}%",))[0]["c"]
    else:
        articles = query("SELECT * FROM articles ORDER BY id DESC LIMIT ? OFFSET ?", (per_page, offset))
        total = query("SELECT COUNT(*) as c FROM articles")[0]["c"]

    total_pages = (total + per_page - 1) // per_page
    return render_template("index.html", articles=articles, search=search,
                           page=page, total_pages=total_pages, total=total)

if __name__ == "__main__":
    app.run(debug=True)
