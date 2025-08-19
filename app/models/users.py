from app import db
from app.models.tasks import Tasks

class Users(db.Model):
    id = db.Column(db.Integer,primary_key=True)
    name = db.Column(db.String(50),nullable=True)
    password = db.Column(db.String(50),nullable=True)  
    email = db.Column(db.String(50),nullable=True,unique=True)
    tasks = db.relationship("Tasks",backref="user",lazy=True)     
