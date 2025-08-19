from flask import Flask,redirect,url_for,request,flash,Blueprint,session,render_template
from app import db
from app.Forms.task_from import Task_form
from app.models.tasks import Tasks 
from app.models.users import Users

tasks_bp = Blueprint("tasks",__name__)

@tasks_bp.route("/tasks",methods=["GET","POST"])
def task_page():
    if "user_id" not in session:
        flash("you need to login to view your task!","warning")
        return redirect(url_for("auth.login"))
    
    form = Task_form()
    
    if form.validate_on_submit() or request.method=="POST": 
       title = form.title.data
       description = form.description.data 
       new_tasks = Tasks(title=title,description=description,status="pending",user_id=session["user_id"])
       db.session.add(new_tasks)
       db.session.commit()
       
    user_id = session["user_id"]
    username = session["username"]
    task = Tasks.query.filter_by(user_id = user_id).all()

    return render_template("task.html",task=task,form=form)

@tasks_bp.route("/tasks/delete/<int:task_id>")
def delete_task(task_id):
    if "user_id" not in session:
        flash("you need to login to view your task!","warning")
        return redirect(url_for("auth.login"))
    task_delete = Tasks.query.filter_by(id=task_id,user_id=session["user_id"]).first()
    if task_delete:
       db.session.delete(task_delete)
       db.session.commit()
       flash("task deleted successfully","success")
       
    else:
       flash("task not found!","danger")
    return redirect(url_for("tasks.task_page"))
        
@tasks_bp.route("/tasks/status/<int:task_id>")
def status(task_id):
    if "user_id" not in session:
          flash("you need to login to view your task!","warning")
          return redirect(url_for("auth.login"))
    task = Tasks.query.filter_by(id=task_id,user_id=session["user_id"]).first()
    if task:
        if task.status == "pending":
            task.status = "progress"
        elif task.status =="progress":
             task.status ="completed"
        else:task.status = "pending"
        db.session.commit()
        flash("status updated!")
        return redirect(url_for("tasks.task_page"))