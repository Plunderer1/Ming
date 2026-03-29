from flask import Flask, send_from_directory
import os

app = Flask(__name__)

@app.route('/')
def index():
    return send_from_directory('html', 'Ming.html')

@app.route('/Ming2.html')
def ming2():
    return send_from_directory('html', 'Ming2.html')

@app.route('/<path:filename>')
def send_html_files(filename):
    return send_from_directory('html', filename)

@app.route('/image/<path:filename>')
def get_image(filename):
    return send_from_directory('image', filename)

if __name__ == '__main__':
    app.run(port=5000, debug=True)
