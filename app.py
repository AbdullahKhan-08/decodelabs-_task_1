from flask import Flask,request,jsonify

app = Flask(__name__)
students = [
    {
        "id":1,
        "name":"Ali"
    }
]

@app.route('/')
def home():
    return jsonify({
        "message" : "Backend API Running Successfully"
    })

@app.route("/students", methods = ['GET'])
def get_student():
    return jsonify(students)

@app.route('/students', methods = ['POST'])
def add_student():
    data = request.get_json()
    
    new_student = {
        "id": len(students) + 1,
        "name": data['name']
         
    }
    students.append(new_student)
    
    return jsonify({
        "message": "student added Succesfully",
        "student": new_student
    }), 201
    
if __name__ == '__main__':
    app.run(debug=True)