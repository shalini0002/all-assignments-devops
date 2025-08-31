from flask import Flask, render_template, request, redirect, url_for, flash
from pymongo import MongoClient
import os
import certifi

app = Flask(__name__)
app.secret_key = "supersecretkey"  # required for flashing messages

# MongoDB Atlas connection string
MONGO_URI = "mongodb+srv://shalini:uZu5uDcRsni9dk94@cluster0.6osqwng.mongodb.net/"
client = MongoClient(MONGO_URI, tlsCAFile=certifi.where())
db = client["mydatabase"]
collection = db["users"]

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        try:
            name = request.form.get("name")
            email = request.form.get("email")

            if not name or not email:
                flash("Both Name and Email are required!", "error")
                return render_template("index.html")

            # Insert into MongoDB
            collection.insert_one({"name": name, "email": email})

            # Redirect to success page
            return redirect(url_for("success"))
        except Exception as e:
            flash(f"Error: {str(e)}", "error")
            return render_template("index.html")
    return render_template("index.html")

@app.route("/success")
def success():
    return render_template("success.html")

if __name__ == "__main__":
    app.run(debug=True)
