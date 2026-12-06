from flask import Flask, request
import logging
app = Flask(__name__)
logging = logging.basicConfig(level=logging)

database = {}

@app.route('/')
def Home():
    return 'Welcome Home'
def is_validated(data):
     name = data['name']
     email = data['email']
     if len(name) < 2:
          print(f'Name should be minimum 5 characters: {name}')
     elif (email.strip().to_lower())   
@app.post('/create')
def create_users():
    data = request.get_json(silent=True)
    name = data['profile']
    if name in database:
            return {"error: table already exist"}
    else:
            database[name] = {}
    return database

@app.get('/users')
def get_users():
    return database

if __name__ == '__main__':
    app.run(port=3000)









