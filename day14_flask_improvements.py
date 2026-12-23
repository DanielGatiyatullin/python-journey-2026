from flask import Flask, render_template, request
import tiktoken

app = Flask(__name__)

encoding = tiktoken.encoding_for_model("gpt-4o")


@app.route("/", methods=["GET", "POST"])
def home():
    token_count = None

    if request.method == "POST":
        prompt = request.form.get("prompt", "").strip()

        if prompt:
            tokens = encoding.encode(prompt)
            token_count = len(tokens)

    return render_template(
        "index.html",
        token_count=token_count
    )


if __name__ == "__main__":
    app.run(debug=True)