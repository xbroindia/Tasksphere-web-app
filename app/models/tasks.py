
from app import db

class Tasks(db.Model):
      id = db.Column(db.Integer,primary_key=True)
      title = db.Column(db.String(50),nullable=False)
      description = db.Column(db.String(200),nullable=False)
      status = db.Column(db.String(50),nullable=False,default="pending")
      user_id =db.Column(db.Integer,db.ForeignKey("users.id"),nullable=False)