from flask import Flask,render_template
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"]="Its_Secret_key342"
    app.config["SQLALCHEMY_DATABASE_URI"]="mysql://root:iamcoder@localhost/tasksphere"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"]=False
    db.init_app(app)
    
    from app.models.users import Users
    from app.models.tasks import Tasks
    
    from app.routes.auth import auth_bp
    from app.routes.task import tasks_bp
    
    app.register_blueprint(auth_bp)
    app.register_blueprint(tasks_bp)
    
    @app.route("/")
    def home():
        return render_template("index.html")
         
    return app
     