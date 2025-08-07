from flask import Flask,render_template,redirect,url_for,request
import sqlite3 as sql
import mysql.connector
from flask_sqlalchemy import SQLAlchemy
import os
app=Flask(__name__)

# @app.route("/dKSBDAKBSN") # this is for url_for example
# @app.route("/")
# @app.route("/home")
# def home():
#     # return "<h1>Hello home page</h1>"
#     return render_template("home.html")

# @app.route("/contact")
# def contact():
#     return render_template("./contact.html")

# @app.route("/account")
# def account():
#     return "<h1>Welcome to Account Page"

# @app.route("/account/card")
# def card():
#     return "<h1>Welcome to Card</h1>"

# Redirect Module
# @app.route("/login/<name>/<int:age>")
# def login(name,age):
#     # return f"The User Name is {name},And The Age is {age}"
#     if age>18:
#         return redirect("/account")
#     else:
#         # return "<h2>Login Failed</h2>"
#         return redirect("/")

# Url_for() Module:

# @app.route("/register")
# def register():
#     return render_template("register.html")
    
# @app.route("/login/<name>/<age>")
# def login(name,age):
#     if int(age)>=18:
#         return redirect(url_for("home"))
#     else:
#         return redirect("/register")

# @app.route("/manager/<names>")
# def manager(names):
#     return f"Welcome {names}"
    
# @app.route("/guest/<names>")   
# def guest(names):
#     return f"Welcome {names}"

# @app.route("/demo/<name>")
# def demo(name):
#     if name=="manager":
#         return redirect(url_for('manager',names=name))
#     else:
#         return redirect(url_for('guest',names=name))


# Data types:
# @app.route('/i_types/<int:a>')
# def i_type(a):
#     return f"the types is {a}"

# @app.route('/s_types/<string:a>')
# def s_type(a):
#     return f"the types is {a}"

# @app.route('/f_types/<float:a>')
# def f_type(a):
#     return f"the types is {a}"

#url Building
# @app.route("/admin/<name>")
# def admin(name):
#     return f"<h2>Welcome {name} to Admin page</h2>"
# @app.route("/user")
# def user():
#     return "<h2>Welcome To User page</h2>"
# @app.route("/manager/<name>")
# def manager(name):
#     return f"Welcome {name} Manager"
# @app.route("/tl")
# def tl():
#     return "<h2>Welcome To Admin page</h2>"

# @app.route("/input/<roll>/<name>")
# def input(roll,name):
#     if roll=="admin":
#         return redirect(url_for("admin",name=name))
#     elif roll=="user":
#         return redirect(url_for("user",name=name))
#     elif roll=="manager":
#         return redirect(url_for("manager",name=name))
#     elif roll=="tl":
#         return redirect(url_for("tl",name=name))
#     else:
#         return "<h2>Enter Valid Name</h2>"
    
#Flow Control:
# @app.route("/variable")
# def variable():
    # name="John"
    # age=25
    # a=[1,2,3,4,5,6]
    # d={
    #     "name":"John",
    #     "age":24,
    #     "mark":100,
    # }
    # new={
    #     "1":{
    #        "name":"Arul",
    #         "age":24,
    #         "mark":80,
    #     },
    #     "2":{
    #         "name":"John",
    #         "age":25,
    #         "mark":90,
    #     }
    # }
    # return render_template("flow_control.html",new=new)

# Template Inheritance:
# @app.route("/")
# @app.route("/home")
# def base():
#     return render_template("base.html")
# @app.route("/contact")
# def contact():
#     return render_template("contact.html")

# @app.route("/aboutus")
# def aboutus():
#     return render_template("aboutus.html")
# @app.route("/account")
# def account():
#     return render_template("account.html")

#Forms&Form Validation:

# @app.route("/")
# def form():
#     return render_template("register.html")
# #WTforms
# @app.route("/register",methods=["POST"])
# def register():
#     name=request.form["username"] #Error
#     password=request.form.get("pass") #None
#     confirm_password=request.form.get("c_psw")
#     email=request.form.get("email")
    
#     if not name or not password or not confirm_password or not email:
#         return "❌ All Values are Required"
#     if len(name)<=3:
#         return "❌ Your Name must be 3 characters"
#     if len(password)<=3:
#         return "❌ The Password is must be 4 values"
#     if password!=confirm_password:
#         return "❌ The Password is mismatch"
#     if "@" not in email or "." not in email:
#         return "❌ Enter Valid Email"
#     return render_template("home.html",name=name,password=password)

# @app.route("/")
# def layout():
#     con=sql.connect("student_db.db")
#     con.row_factory=sql.Row
#     cur=con.cursor()
#     cur.execute("select * from user")
#     data=cur.fetchall()
#     con.commit()
#     return render_template("layout_sql.html",datas=data)


# @app.route("/get")
# def get():
#     return render_template("add_user.html")
    
    
# @app.route("/add",methods=["POST"])
# def add():
#     if request.method=='POST':
#         name=request.form.get("username")
#         email=request.form.get("email")
    
#         con=sql.connect("student_db.db")
#         con.row_factory=sql.Row
#         cur=con.cursor()
#         cur.execute("insert into user(username,email) values(?,?)",(name,email))
#         con.commit()
#     # con.close()
#     # return render_template("layout_sql.html")
#     return redirect("/")
    
    
# @app.route("/getedit/<int:id>",methods=["POST","GET"])
# def getedit(id):
#     con=sql.connect("student_db.db")
#     con.row_factory=sql.Row
#     cur=con.cursor()
#     cur.execute("select * from user where uid=?",(id,))
#     data=cur.fetchone()
#     con.commit()
#     return render_template("getedit.html",datas=data)
    
# @app.route("/update/<id>",methods=["POST"])   
# def update(id):
#     name=request.form.get("username")
#     email=request.form.get("email")
    
#     con=sql.connect("student_db.db")
#     con.row_factory=sql.Row
#     cur=con.cursor()
#     cur.execute("UPDATE USER SET username=? ,email=? where uid=?",(name,email,id))
#     con.commit()
    
#     return redirect("/")
    
# @app.route("/delete/<id>",methods=["POST" ,"GET"])    
# def delete(id):
#     con=sql.connect("student_db.db")
#     con.row_factory=sql.Row
#     cur=con.cursor()
#     cur.execute("delete from user where uid=?",(id,))
#     con.commit()
    
#     return redirect("/")
    
# @app.route("/")    
# def home():
#     return "<h3>Welcome</h3>"
    
# @app.route("/create")
# def create_table():
#     conn=mysql.connector.connect(
#         host="localhost",
#         user="",
#         password="",
#         database="",
#         port=""
#     )
#     cur=conn.cursor()
#     cur.execute("create table if not exists students(id int auto_increment primary key,name varchar(100),mark int)")
#     conn.commit()
#     conn.close()
#     return "table created successfully..."

# def table():
#     conn=mysql.connector.connect(
#         host="localhost",
#         user="",
#         password="",
#         database=""
#     )
#     cur=conn.cursor()
#     cur.execute("create table if not exists students(id int auto_increment primary key,name varchar(100),mark int)")
#     conn.commit()
#     conn.close()
#     return "table created successfully..."
   
# app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database1.db' #Give The location of the database
basedir = os.path.abspath(os.path.dirname(__file__))
db_path = os.path.join(basedir, "mydata.db")
app.config['SQLALCHEMY_UDATABASE_RI'] = f'sqlite:///{db_path}'

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False # disabling the warnings

db=SQLAlchemy(app) 

#Initialize the table and column here
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String)
    email = db.Column(db.String)

#create the table and column here
with app.app_context():
    db.create_all()
    
    #insert the data here
    user = User(name="John",email="John@gmail.com") 
    db.session.add(user) #Add the data to table
    db.session.commit() #Save the data to table
    #This is for confirmation messgae
    print("Table created and user add successfully...")
    


if __name__=="__main__":
    # app.run()
    app.run(debug=True)
    # app.run(host='0.0.0.0',port=9000)