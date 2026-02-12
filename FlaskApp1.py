from flask import Flask, request, jsonify

app = Flask(__name__)

DATA = [
    {"id": 1, "Country": "USA", "lat": 38.79, "lon": 106.53},
    {"id": 2, "Country": "MEXICO", "lat": 23.63, "lon": 102.55 },
    {"id": 3, "Country": "CHILE", "lat": 35.67, "lon": 71.54 }
]

@app.route("/")
def index():
    return """
      <h1> Flask Micro-API </h1>
    <p> Try these endpoints! : </p>
    <ul>
        <li><a href = "/hello">/hello</a></li>
        <li><a href = "/data">/data</a></li>
    </ul> 
    
    """

@app.route("/hello")
def hello():
    return jsonify({"message": "Hello! Welcome to Fabianne's Page"}), 200

@app.route("/data", methods=['GET', 'POST'])
def data():
    if request.method == 'POST':
        add_new = request.get_json()
        add_new['id'] = len(DATA) + 1
        DATA.append(add_new)
        return jsonify({"message" : " New data added successfully", "added": add_new}), 201
    else:
        return jsonify(DATA), 200

if __name__ == '__main__':
    app.run(debug=True)


