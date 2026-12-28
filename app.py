from flask import Flask, render_template, request, redirect, url_for, flash, Response
from database import init_db, get_db
from datetime import date, datetime
import csv
import io

app = Flask(__name__)
app.config["SECRET_KEY"] = "change-this-before-deploying"
init_db()

CATEGORIES = ["Food", "Transport", "Housing", "Bills", "Shopping", "Health", "Education", "Entertainment", "Salary", "Other"]

@app.template_filter("money")
def money(value):
    return f"{(value or 0):,.2f}"

@app.route("/")
def dashboard():
    db = get_db()
    month = request.args.get("month", date.today().strftime("%Y-%m"))
    start = f"{month}-01"
    rows = db.execute("""
        SELECT * FROM transactions
        WHERE strftime('%Y-%m', transaction_date) = ?
        ORDER BY transaction_date DESC, id DESC
    """, (month,)).fetchall()
    totals = db.execute("""
        SELECT
          COALESCE(SUM(CASE WHEN kind='income' THEN amount ELSE 0 END),0) income,
          COALESCE(SUM(CASE WHEN kind='expense' THEN amount ELSE 0 END),0) expenses
        FROM transactions WHERE strftime('%Y-%m', transaction_date)=?
    """, (month,)).fetchone()
    category_rows = db.execute("""
        SELECT category, SUM(amount) total FROM transactions
        WHERE kind='expense' AND strftime('%Y-%m', transaction_date)=?
        GROUP BY category ORDER BY total DESC
    """, (month,)).fetchall()
    recent = db.execute("SELECT * FROM transactions ORDER BY transaction_date DESC, id DESC LIMIT 5").fetchall()
    return render_template("dashboard.html", month=month, rows=rows, totals=totals,
                           category_rows=category_rows, recent=recent, categories=CATEGORIES)

@app.route("/transactions")
def transactions():
    db = get_db()
    q = request.args.get("q", "").strip()
    kind = request.args.get("kind", "")
    sql = "SELECT * FROM transactions WHERE 1=1"
    params = []
    if q:
        sql += " AND (title LIKE ? OR category LIKE ? OR note LIKE ?)"
        params += [f"%{q}%"] * 3
    if kind in ("income", "expense"):
        sql += " AND kind=?"
        params.append(kind)
    sql += " ORDER BY transaction_date DESC, id DESC"
    rows = db.execute(sql, params).fetchall()
    return render_template("transactions.html", rows=rows, q=q, kind=kind)

@app.route("/add", methods=["POST"])
def add_transaction():
    title = request.form.get("title", "").strip()
    kind = request.form.get("kind", "")
    category = request.form.get("category", "Other")
    try:
        amount = float(request.form.get("amount", "0"))
    except ValueError:
        amount = 0
    transaction_date = request.form.get("transaction_date", "")
    note = request.form.get("note", "").strip()
    if not title or kind not in ("income", "expense") or amount <= 0:
        flash("Please enter a title, valid type, and amount greater than zero.", "error")
        return redirect(url_for("dashboard"))
    try:
        datetime.strptime(transaction_date, "%Y-%m-%d")
    except ValueError:
        flash("Please choose a valid date.", "error")
        return redirect(url_for("dashboard"))
    if category not in CATEGORIES:
        category = "Other"
    db = get_db()
    db.execute("INSERT INTO transactions(title, kind, category, amount, transaction_date, note) VALUES(?,?,?,?,?,?)",
               (title, kind, category, round(amount, 2), transaction_date, note))
    db.commit()
    flash("Transaction added successfully.", "success")
    return redirect(url_for("dashboard"))

@app.route("/delete/<int:transaction_id>", methods=["POST"])
def delete_transaction(transaction_id):
    db = get_db()
    db.execute("DELETE FROM transactions WHERE id=?", (transaction_id,))
    db.commit()
    flash("Transaction deleted.", "success")
    return redirect(request.referrer or url_for("transactions"))

@app.route("/export.csv")
def export_csv():
    db = get_db()
    rows = db.execute("SELECT title, kind, category, amount, transaction_date, note FROM transactions ORDER BY transaction_date DESC").fetchall()
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["Title", "Type", "Category", "Amount", "Date", "Note"])
    writer.writerows([tuple(row) for row in rows])
    return Response("\ufeff" + output.getvalue(), mimetype="text/csv",
                    headers={"Content-Disposition": "attachment; filename=transactions.csv"})

if __name__ == "__main__":
    app.run(debug=True)
