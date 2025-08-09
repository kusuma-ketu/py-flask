from flask import Blueprint, jsonify, request

main = Blueprint('main', __name__)
@app.route('/hello', methods=['GET'])
def hello():
    return jsonify({"message": "Hello"})

@app.route('/greet', methods=['GET'])
def greet():
    name = request.args.get('name', 'Guest')
    return jsonify({"message": f"Hello, {name}!"})

@app.route('/echo', methods=['POST'])
def echo():
    data = request.get_json()
    return jsonify({"sent": data})
