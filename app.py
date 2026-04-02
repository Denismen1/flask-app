from flask import Flask

app=Flask(__name__)
@app.route("/")
def home():
    return "Salut !Prima mea aplicatie Flask merge"
if __name__ == "__main__":
    app.run(debug=True)