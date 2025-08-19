from flask import redirect,url_for,request,flash,Blueprint,render_template,session
from app.models.users import Users
from app.Forms.login_from import Login_form 
from app import db
from werkzeug.security import check_password_hash
from app.Forms.register_form import Register_form
from werkzeug.security import generate_password_hash
auth_bp = Blueprint("auth",__name__)

usersdata={
    "hamdan":"1234567",
    "rohan":"1234567"
}


@auth_bp.route('/login',methods=["POST","GET"])
def login():        
     form = Login_form()
     if form.validate_on_submit():
 
        username = form.username_email.data
        password = form.password.data
        
        user = Users.query.filter((Users.name == username) | (Users.email==username)).first()
        
        if user and check_password_hash(user.password,password) :
          session["user_id"] = user.id  
          session["username"] = user.name
          flash(f"welcome {username} to TaskCenter","success")
          return redirect(url_for("tasks.task_page"))
        else:
          flash("Invalid username or password","danger")
      
     return render_template("login.html",form=form)


@auth_bp.route("/logout")
def logout():
    session.pop("username")
    session.pop("user_id")
    return redirect(url_for("home"))


@auth_bp.route("/register",methods=["POST","GET"])
def register():
    rgst_form = Register_form()
    if rgst_form.validate_on_submit(): 
        username = rgst_form.username.data
        email = rgst_form.email.data 
        password = generate_password_hash(rgst_form.password.data) 
        
        newusers = Users(name=username,email=email,password=password)
        
        db.session.add(newusers)
        db.session.commit()
        
        return(redirect(url_for("auth.login"))) 
    return render_template("register.html",form=rgst_form)