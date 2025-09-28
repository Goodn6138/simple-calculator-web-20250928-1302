from flask import Flask, send_from_directory, render_template_string
import os

app = Flask(__name__, static_folder='static')

# Serve the main page
@app.route('/')
def index():
    # The HTML file is static; we can just send it.
    return send_from_directory('', 'index.html')

# Serve static files (JS, CSS, etc.)
@app.route('/static/<path:filename>')
def static_files(filename):
    return send_from_directory(app.static_folder, filename)

if __name__ == '__main__':
    # Use host=0.0.0.0 to make it reachable when containerized
    app.run(host='0.0.0.0', port=5000, debug=True)
