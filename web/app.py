# web/app.py
from flask import Flask, render_template

# Initialize the Flask app
app = Flask(__name__)

@app.route('/')
def dashboard():
    """Renders the main dashboard page."""
    # In the future, you will pass event data to the template
    return render_template('index.html')

if __name__ == '__main__':
    # Runs the web server
    app.run(debug=True, port=5001) # Using port 5001 to avoid conflicts