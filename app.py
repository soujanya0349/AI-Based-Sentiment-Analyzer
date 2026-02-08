from flask import Flask, render_template, request
from sentiment_model import analyze_sentiment
from database import save_result, get_all_results
import matplotlib.pyplot as plt

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    sentiment = score = None

    if request.method == "POST":
        text = request.form["text"]
        sentiment, score = analyze_sentiment(text)
        save_result(text, sentiment, score)

    results = get_all_results()
    sentiments = [r["sentiment"] for r in results]

    # Visualization
    if sentiments:
        plt.figure()
        plt.hist(sentiments)
        plt.savefig("static/report.png")
        plt.close()

    return render_template("index.html",
                           sentiment=sentiment,
                           score=score)

if __name__ == "__main__":
    app.run(debug=True)
