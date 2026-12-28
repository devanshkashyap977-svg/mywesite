from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html>
    <head>
        <title>My First Website</title>
    </head>
    <body>
        <h1>Welcome to My Website!</h1>
        <p>This is my first Python website.</p>
    </body>
    </html>
    """

if __name__ == '__main__':
    app.run(debug=True)