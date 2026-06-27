from flask import Flask, render_template
import requests
from database import init_db, insert_quote, get_history

app = Flask(__name__)

# Initialize database
init_db()


@app.route("/")
def home():
    history = get_history()
    return render_template(
        "index.html",
        quote=None,
        author=None,
        history=history
    )


@app.route("/generate")
def generate():
    try:
        # Working Quotes API
        url = "https://dummyjson.com/quotes/random"

        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        quote = data["quote"]
        author = data["author"]

        # Save to database
        insert_quote(quote, author)

    except requests.exceptions.RequestException:
        quote = "Unable to fetch quote. Please check your internet connection."
        author = "System"

    history = get_history()

    return render_template(
        "index.html",
        quote=quote,
        author=author,
        history=history
    )


if __name__ == "__main__":
    app.run(debug=True)