from flask import Flask, render_template, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

@app.route('/')
def home():
    return render_template('index.html')  # Use a standard template

@app.route('/api/data', methods=['POST'])
def parse_data():
    if request.is_json:
        data = request.get_json()
        print("Received JSON data:", data)
    else:
        data = request.form.to_dict()
        print("Received nothing")
        
    return jsonify({'received': data})


@app.route('/api/student', methods=['GET'])
def get_student():
        demo_student = {
            'id': 1,
            'name': 'John Doe',
            'age': 20,
            'major': 'Computer Science'
        }
        return jsonify(demo_student)
   
 

if __name__ == '__main__':
    app.run(debug=True)