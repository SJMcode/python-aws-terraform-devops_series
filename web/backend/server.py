# reviews = [
#     {
#         "name": "Ananya Nair",
#         "designation": "Product Manager",
#         "image": "https://i.pravatar.cc/150?img=5",
#         "review": "The workflow feels much smoother since switching to this tool. Our team saves hours every week."
#     },
#     {
#         "name": "Rohan Menon",
#         "designation": "Frontend Engineer",
#         "image": "https://i.pravatar.cc/160?img=5",
#         "review": "Clean interface, fast load times, and reliable performance across devices. Setup took less than ten minutes."
#     },
#     {
#         "name": "Priya Krishnan",
#         "designation": "Operations Lead",
#         "image": "https://pravatar.cc",
#         "review": "Support was quick and helpful when we migrated our data. Reporting features give clear visibility at a glance."
#     },
#     {
#         "name": "Vikram Desai",
#         "designation": "Founder",
#         "image": "https://pravatar.cc",
#         "review": "Strong value for a growing business. It covers our daily needs without adding unnecessary complexity."
#     }
# ]


from flask import Flask, render_template, request, redirect
from uuid import uuid4
app = Flask(__name__)

@app.route('/website')
def get_profile():
   
    edit_id = request.args.get("edit_id")
    edit_user = newDB["users"].get(edit_id) if edit_id else None
    fetchedUsers = list(newDB["users"].values())
    
    return render_template('website.html', users=fetchedUsers, edit_user=edit_user)
    
newDB = {
    "users":{}
}

@app.post('/v1/users/new')
def create_users():
    name = request.form.get("name","").strip()
    role = request.form.get("role","").strip()
    place = request.form.get("place","").strip()
    date_j = request.form.get("date","").strip()
    phone = request.form.get("phone","").strip()
    email = request.form.get("email","").strip()
    user_id=str(uuid4())[:8]
    newDB["users"][user_id]={
        "user_id":user_id,
        "name":name,
        "role":role,
        "place":place,
        "join_date":date_j,
        "phone":phone,
        "email":email
    }
    return redirect('/website')


@app.route('/v1/users/delete/<user_id>')
def delete_user(user_id):
    newDB["users"].pop(user_id, None)
    return redirect('/website')

@app.post('/v1/users/update/<user_id>')
def update_user(user_id):
    if user_id in newDB["users"]:
        newDB["users"][user_id].update({
            "name": request.form.get("name", "").strip(),
            "role": request.form.get("role", "").strip(),
            "place": request.form.get("place", "").strip(),
            "join_date": request.form.get("date", "").strip(),
            "phone": request.form.get("phone", "").strip(),
            "email": request.form.get("email", "").strip()
        })
    return redirect('/website')



if __name__=='__main__':
    app.run(debug=True)