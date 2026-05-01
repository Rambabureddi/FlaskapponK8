from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    return jsonify(message='Hi I am Yeshu, I am a chatbot created by Yeshu babay. How can I assist you today?')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
