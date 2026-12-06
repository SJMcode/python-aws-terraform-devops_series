from flask import Flask, request
import sys
app = Flask(__name__)
print(app.name)

database = {}

@app.route('/')
def Home():
    return 'Welcome Home'

@app.post('/create')
def create_table():

	data = request.get_json(silent=True)
	table_name = data['table_name']

	if table_name in database:
		return {"error: table already exist"}
	else:
		database[table_name] = {}
	return database

# curl -X  POST -H "Content-type: application/json" 'http://127.0.0.1:5000/create' -d '{"table_name": "users"}'

@app.get('/get_tables')
def get_tables():
	return database

if __name__ == "__main__":
    app.run()
