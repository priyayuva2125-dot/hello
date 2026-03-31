from flask import Flask,render_template,request,redirect
import mysql.connector


import random
import os
from urllib.parse import urlparse
 
app = Flask(__name__)
 
# 🔥 GET DATABASE URL
db_url = os.getenv("mysql://root:tHRGADEPZvoEKlDOsPijlYBWzJhAajUr@interchange.proxy.rlwy.net:56035/railway")
 
# 👉 fallback for local testing (IMPORTANT)
if not db_url:
    db_url = "mysql://root:tHRGADEPZvoEKlDOsPijlYBWzJhAajUr@interchange.proxy.rlwy.net:56035/railway"
 
url = urlparse(db_url)
 
# 🔥 DATABASE CONNECTION
db = mysql.connector.connect(
    host=url.hostname,
    user=url.username,
    password=url.password,
    database=url.path[1:],   # ✅ correct way (remove "/")
    port=url.port
)
 
cursor = db.cursor()


cursor = db.cursor()

@app.route('/')
def home():
    cursor.execute("SELECT * FROM customer")
    data = cursor.fetchall()
    return render_template("index.html",records=data)

@app.route('/insert',methods=['POST'])
def insert():
    name = request.form['name']
    mobile = request.form['mobile']
    amount = request.form['amount']
    location = request.form['location']

    cursor.execute("INSERT INTO customer VALUES(%s,%s,%s,%s)",
                   (name,mobile,amount,location))
    db.commit()
    return redirect('/')

@app.route('/delete/<mobile>')
def delete(mobile):
    cursor.execute("DELETE FROM customer WHERE mobile=%s",(mobile,))
    db.commit()
    return redirect('/')

@app.route('/update',methods=['POST'])
def update():
    name = request.form['name']
    mobile = request.form['mobile']
    amount = request.form['amount']
    location = request.form['location']

    cursor.execute("""UPDATE customer 
                      SET name=%s,amount=%s,location=%s 
                      WHERE mobile=%s""",
                      (name,amount,location,mobile))
    db.commit()
    return redirect('/')

if __name__ == "__main__":
    app.run(debug=True)