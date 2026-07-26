from flask import Flask, jsonify, request

# test github version
# Initialize the Flask application
app = Flask(__name__)


@app.route('/')
def home():
    return "<h1>Welcome to the Practice Hub</h1><p>Navigate to /tool-a or /tool-b</p>"


# Tool A: GET request example (reads URL parameters)
@app.route('/tool-a')
def tool_a():
    x = request.args.get('x', default=0.0, type=float)
    y = request.args.get('y', default=0.0, type=float)
    result = x + y

    return jsonify({
        "tool": "Calculator",
        "operation": "addition",
        "x": x,
        "y": y,
        "result": result
    })


# Tool B: POST request example (reads JSON body)
# Notice we added methods=['POST'] to allow this specific type of request
@app.route('/tool-b', methods=['POST'])
def tool_b():
    # Retrieve the JSON data sent by the user
    data = request.get_json()

    # Safety check: ensure they actually sent data and included a 'text' field
    if not data or 'text' not in data:
        return jsonify({"error": "Please provide JSON data with a 'text' field"}), 400

    # Extract the text and format it (convert to uppercase)
    original_text = data['text']
    formatted_text = original_text.upper()

    # Return the processed data
    return jsonify({
        "tool": "B",
        "operation": "uppercase_formatter",
        "original": original_text,
        "formatted": formatted_text
    })


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8083, debug=True)