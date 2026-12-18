from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = (
    'sqlite:///apps.db?timeout=20'
)
db=SQLAlchemy(app)
class User(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String(100),nullable=False)
    email=db.Column(db.String(100),nullable=False)
    age=db.Column(db.Integer)


class shreyas(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer)

"""inserting data in to table"""
@app.route("/create-user",methods=['GET','POST'])
def create_user():
    user=shreyas(name="name",email="name@gmail.com",age=20)
    db.session.add(user)
    db.session.commit()
    return "user created successfully"

"""create multiple users"""
@app.route("/create-multiple",methods=['GET','POST'])
def create_multiple():
    users = [
        shreyas(name="Raj", email="raj@gmail.com", age=21),
        shreyas(name="Shreyas", email="shreyas@gmail.com", age=22),
        shreyas(name="Rahul", email="rahul@gmail.com", age=23),
        shreyas(name="Kiran", email="kiran@gmail.com", age=24)
    ]
    for user in users:
        db.session.add(user)
    db.session.commit()
    return "user created multiple successfully"
@app.route('/')
def hello_world():
    return 'Hello World!'
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)