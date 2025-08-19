from app import create_app, db
from app.models.users import Users
from app.models.tasks import Tasks

app = create_app()

with app.app_context():
    db.create_all()
    print("Database tables created!")   

if __name__ == "__main__":
    app.run(debug=True)
