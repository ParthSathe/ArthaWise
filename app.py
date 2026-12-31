from flask import Flask, render_template, request, redirect, flash, session
import sqlite3
import math
from auth import setup_users, add_user, verify_user, login_required
app=Flask(__name__); app.secret_key="replace-with-a-long-random-secret"; DB="spendwise.db"
EXPENSE_CATEGORIES = ["Food & Dining", "Groceries", "Transport", "Shopping", "Bills & Utilities", "Rent", "Health & Medical", "Education", "Entertainment", "Travel", "Personal Care", "Subscriptions", "Gifts & Donations", "Other"]
INCOME_CATEGORIES = ["Salary", "Freelance", "Business", "Investment", "Gift", "Refund", "Other"]
def db():
    c=sqlite3.connect(DB); c.row_factory=sqlite3.Row; return c
def init():
    with db() as c:
        setup_users(c)
        c.execute("""CREATE TABLE IF NOT EXISTS transactions(
        id INTEGER PRIMARY KEY AUTOINCREMENT,user_id INTEGER NOT NULL,title TEXT NOT NULL,
        amount REAL NOT NULL,kind TEXT NOT NULL,category TEXT NOT NULL,txn_date TEXT NOT NULL,
        FOREIGN KEY(user_id) REFERENCES users(id))""")

@app.route("/register",methods=["GET","POST"])
def register():
    if request.method=="POST":
        name=request.form.get("name","").strip()
        email=request.form.get("email","").strip()
        password=request.form.get("password","")
        if not name or not email or len(password)<8:
            flash("Enter your name, email and a password of at least 8 characters.")
        else:
            try:
                with db() as c: add_user(c,name,email,password)
                flash("Account created. Please log in.")
                return redirect("/login")
            except sqlite3.IntegrityError:
                flash("This email is already registered.")
    return render_template("auth.html",mode="register",brand="ArthaWise",eyebrow="ARTHA · PERSONAL FINANCE",tagline="Your money, organized.")

@app.route("/login",methods=["GET","POST"])
def login():
    if request.method=="POST":
        with db() as c: user=verify_user(c,request.form.get("email",""),request.form.get("password",""))
        if user:
            session.clear(); session["user_id"]=user["id"]; session["user_name"]=user["name"]
            return redirect("/")
        flash("Invalid email or password.")
    return render_template("auth.html",mode="login",brand="ArthaWise",eyebrow="ARTHA · PERSONAL FINANCE",tagline="Your money, organized.")

@app.post("/logout")
def logout():
    session.clear()
    flash("You have logged out.")
    return redirect("/login")

@app.route("/",methods=["GET","POST"])
@login_required
def home():
    if request.method=="POST":
        try:
            amount=float(request.form["amount"].strip())
            title=request.form.get("title", "").strip()
            kind=request.form.get("kind", "")
            category=request.form.get("category", "").strip()
            custom_category=request.form.get("custom_category", "").strip()
            txn_date=request.form.get("txn_date", "").strip()
            allowed_categories = EXPENSE_CATEGORIES if kind == "Expense" else INCOME_CATEGORIES if kind == "Income" else []
            if category == "Other":
                category=custom_category
            if (not math.isfinite(amount) or amount <= 0 or
                    kind not in ("Income", "Expense") or
                    not title or not category or
                    request.form.get("category") not in allowed_categories or not txn_date):
                raise ValueError()
            with db() as c:
                c.execute("INSERT INTO transactions(user_id,title,amount,kind,category,txn_date) VALUES(?,?,?,?,?,?)",
                (session["user_id"],title,amount,kind,category,txn_date))
            flash("Transaction saved.")
        except (ValueError,KeyError): flash("Enter valid transaction details.")
        return redirect("/")
    uid=session["user_id"]
    with db() as c:
        rows=c.execute("SELECT * FROM transactions WHERE user_id=? ORDER BY txn_date DESC",(uid,)).fetchall()
        income=c.execute("SELECT COALESCE(SUM(amount),0) FROM transactions WHERE user_id=? AND kind='Income'",(uid,)).fetchone()[0]
        expense=c.execute("SELECT COALESCE(SUM(amount),0) FROM transactions WHERE user_id=? AND kind='Expense'",(uid,)).fetchone()[0]
    return render_template("index.html",rows=rows,income=income,expense=expense,
                           expense_categories=EXPENSE_CATEGORIES, income_categories=INCOME_CATEGORIES)
@app.post("/delete/<int:tid>")
@login_required
def delete(tid):
    with db() as c: c.execute("DELETE FROM transactions WHERE id=? AND user_id=?",(tid,session["user_id"]))
    return redirect("/")
if __name__=="__main__": init(); app.run(debug=True)
