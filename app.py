from flask import Flask, render_template, request
import requests

app = Flask(__name__)

# 🔑 Replace with your actual API key from NewsAPI
API_KEY = "YOUR_API_KEY"

# Base URLs
TOP_HEADLINES_URL = "https://newsapi.org/v2/top-headlines"
SEARCH_URL = "https://newsapi.org/v2/everything"


# 🏠 Home Page - Top Headlines
@app.route("/")
def home():
    params = {
        "country": "in",
        "apiKey": API_KEY
    }

    try:
        response = requests.get(TOP_HEADLINES_URL, params=params)
        data = response.json()

        if data.get("status") == "ok":
            articles = data.get("articles", [])
        else:
            articles = []
            print("API Error:", data)

    except Exception as e:
        articles = []
        print("Error:", e)

    return render_template("index.html", articles=articles)


# 📂 Category Page
@app.route("/category/<category>")
def category(category):
    params = {
        "country": "in",
        "category": category,
        "apiKey": API_KEY
    }

    try:
        response = requests.get(TOP_HEADLINES_URL, params=params)
        data = response.json()

        if data.get("status") == "ok":
            articles = data.get("articles", [])
        else:
            articles = []
            print("API Error:", data)

    except Exception as e:
        articles = []
        print("Error:", e)

    return render_template("category.html", articles=articles, category=category)


# 🔍 Search News
@app.route("/search", methods=["POST"])
def search():
    query = request.form.get("query")

    params = {
        "q": query,
        "apiKey": API_KEY
    }

    try:
        response = requests.get(SEARCH_URL, params=params)
        data = response.json()

        if data.get("status") == "ok":
            articles = data.get("articles", [])
        else:
            articles = []
            print("API Error:", data)

    except Exception as e:
        articles = []
        print("Error:", e)

    return render_template("index.html", articles=articles)


# ▶️ Run App
if __name__ == "__main__":
    app.run(debug=True)