from flask import Flask, render_template, request

from summarizer import summarize_text

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    text = ""
    summary = ""
    error = ""
    ratio = 0.35

    if request.method == "POST":
        text = request.form.get("text", "").strip()
        ratio_raw = request.form.get("ratio", "0.35")

        try:
            ratio = float(ratio_raw)
        except ValueError:
            ratio = 0.35

        ratio = max(0.1, min(ratio, 0.9))

        if not text:
            error = "Please enter text to summarize."
        else:
            try:
                summary = summarize_text(text, ratio=ratio)
            except Exception as exc:
                error = f"Failed to summarize text: {exc}"

    return render_template(
        "index.html",
        text=text,
        summary=summary,
        error=error,
        ratio=ratio,
    )


if __name__ == "__main__":
    app.run(debug=True)
