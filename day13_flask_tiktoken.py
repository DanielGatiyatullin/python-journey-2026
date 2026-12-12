from flask import Flask, request
import tiktoken

app = Flask(__name__)

encoding = tiktoken.encoding_for_model("gpt-4o")


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        prompt = request.form["prompt"]

        tokens = encoding.encode(prompt)
        token_count = len(tokens)

        return f"""
            <h1>Твой запрос:</h1>
            <p>{prompt}</p>
            <h2>Результат:</h2>
            <p>Количество токенов: {token_count}</p>
        """

    return """
        <form method="POST">
            <textarea name="prompt"></textarea>
            <button type="submit">Рассчитать</button>
        </form>
    """


if __name__ == "__main__":
    app.run(debug=True)