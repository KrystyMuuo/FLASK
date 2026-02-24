# import flask 
from flask import *
import pymysql
import os

# initialize the app 
app=Flask(__name__)

# configure the upload folder 
app.config["UPLOAD_FOLDER"]="static/images"
# define your route/endpoint 
@app.route("/api/signup", methods=["POST"])

# define your function to sign up
def signup():
    # get user inputs from the form
    username=request.form["username"]
    email=request.form["email"]
    password=request.form["password"]
    phone=request.form["phone"]

    # print user info in terminal
    print("our username is", username)
    print("our email is",email)
    print("oue password is", password)
    print("our phone is",phone)

    #  establish connection to database
    connection=pymysql.connect(host="localhost",user="root",password="",database="higgssokogarden")

    # define your cursor
    cursor=connection.cursor()

    # define sql insert
    sql="insert into users(username,email,password,phone) values(%s,%s,%s,%s)"

    # define your data 
    # NB: its the user inputs from step 3
    data=(username,email,password,phone)

    # execute/run query 
    cursor.execute(sql,data)

    # save changes/commit 
    connection.commit()

    # return response to the user 
    return jsonify({"message":"signup successful"
    ""})




# signin/login 

# define route
@app.route("/api/signin", methods=["POST"])
# define function 
def signin():
    # obtain  user inputs from form
    email=request.form["email"]
    password=request.form["password"]
    # connect database
    connection=pymysql.connect(user="root",password="", database="higgssokogarden",host="localhost")
    # define cursor 
    cursor=connection.cursor(pymysql.cursors.DictCursor)
    # sql select
    sql="select* from users where email=%s and password=%s"
    # define data 
    data=(email,password)
    # execute query 
    cursor.execute(sql,data)
    # check if the user exists
    if cursor.rowcount==0:
        return jsonify({"message":"sign in failed"})
    else:
        #fetch user
        user=cursor.fetchone()
        return jsonify({"message":"sign in successful","user":user})
    

# add products
# define route
@app.route("/api/addproduct", methods=["POST"])
# define function 
def addproducts():
    # get inputs from form
    product_name=request.form["product_name"]
    product_description=request.form["product_description"]
    product_cost=request.form["product_cost"]
    product_photo=request.files["product_photo"]

    # get file name
    filename=product_photo.filename

    # specify where image will be saved 
    photopath=os.path.join(app.config["UPLOAD_FOLDER"],filename)

    # save photo 
    product_photo.save(photopath)

    # connect sql 
    connection=pymysql.connect(host="localhost", user="root",database="higgssokogarden", password="")
    # define cursor 
    cursor=connection.cursor()
    # sql insert
    sql="insert into product_details(product_name,product_description,product_cost,product_photo) values(%s,%s,%s,%s)"
    # define data 
    data=(product_name,product_description,product_cost,filename)
    # execute/run query 
    cursor.execute(sql,data)
    # commit/save changes 
    connection.commit()
    # response 
    return jsonify ({"message":"product added successfully"})


# get/ fetch products
# define route/endpoint
@app.route("/api/getproducts")
# define function 
def getproducts():
    # connect database
    connection=pymysql.connect(host="localhost",user="root",database="higgssokogarden", password="")
    # define cursor 
    cursor=connection.cursor(pymysql.cursors.DictCursor)
    # define sql 
    sql="select * from product_details"
    # execute query 
    cursor.execute(sql)
    # fetch all products
    allproducts=cursor.fetchall()

    return jsonify(allproducts)

# addofficesupplies
# define route 
@app.route("/api/addofficesupplies", methods=["POST"])
# define function 
def addofficesupplies():
    # inputs from form
    name=request.form["name"]
    brand=request.form["brand"]
    category=request.form["category"]
    price=request.form["price"]
    stock=request.form["stock"]
    photo=request.files["photo"]

    # get file name
    filename=photo.filename

    # specify where image will be saved 
    photopath=os.path.join(app.config["UPLOAD_FOLDER"],filename)

    # save photo 
    photo.save(photopath)

    # connect sql 
    connection=pymysql.connect(host="localhost",user="root",database="higgssokogarden", password="")
    # define cursor 
    cursor=connection.cursor()
    # sql insert
    sql="insert into officesupplies(name,brand,category,price,stock,photo) values(%s,%s,%s,%s,%s,%s)"
    # define data 
    data=(name,brand,category,price,stock,filename)
    # execute/run query 
    cursor.execute(sql,data)
    # commit/save changes 
    connection.commit()
    # response 
    return jsonify({"message":"office supply added successfully"})


# get/ fetch office supplies
# define route/endpoint
@app.route("/api/getofficesupplies")
# define function 
def getofficesupplies():
    # connect database
    connection=pymysql.connect(host="localhost",user="root",database="higgssokogarden", password="")
    # define cursor 
    cursor=connection.cursor(pymysql.cursors.DictCursor)
    # define sql 
    sql="select * from officesupplies"
    # execute query 
    cursor.execute(sql)
    # fetch all products
    allofficesupplies=cursor.fetchall()

    return jsonify(allofficesupplies)
    

   















# run the app 
app.run(debug=True) 


    
