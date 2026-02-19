from flask import Flask,render_template,request,redirect,url_for
from flask_mysqldb import MySQL

app = Flask(__name__)

app.config['MYSQL_USER'] ='root'
app.config['MYSQL_PASSWORD'] ='Pallavi28@'
app.config['MYSQL_HOST'] ='localhost'
app.config['MYSQL_PORT'] =3306
app.config['MYSQL_DB'] ='cloudKit_db'

mysql = MySQL(app)

@app.route("/")
def home():
    return render_template("home.html")


@app.route("/menu")
def menu():
    return render_template("menu.html")

@app.route("/orderform")
def orderform():
    return render_template("orderform.html")


@app.route("/saveOrder",methods=['POST','GET'])
def saveOrder():
    if request.method == 'POST':
        orderId = request.form['orderId']
        orderName = request.form['orderName']
        orderPho = request.form['orderPho']
        orderAddr = request.form['orderAddr']
        orderFood = request.form['orderFood']
        orderQuan = request.form['orderQuan']
        orderInst = request.form['orderInst']
        orderPay = request.form['orderPay']


        cursor = mysql.connection.cursor()
        sql ="insert into orderTable(orderId,orderName,orderPho,orderAddr,orderFood,orderQuan,orderInst,orderPay) values(%s,%s,%s,%s,%s,%s,%s,%s)"
        cursor.execute(sql,(orderId,orderName,orderPho,orderAddr,orderFood,orderQuan,orderInst,orderPay))
        mysql.connection.commit()

    return redirect(url_for('menu'))

@app.route("/order")
def viewOrder():
    cursor = mysql.connection.cursor()
    cursor.execute("select * from orderTable")
    foodOrder = cursor.fetchall()
    mysql.connection.commit()
    return render_template("viewOrder.html",foodOrder = foodOrder)

@app.route("/deleteFood/<int:orderId>")
def DeleteFood(orderId):
    cursor = mysql.connection.cursor()
    sql = "delete from orderTable where orderId=%s"
    cursor.execute(sql,(orderId,))
    mysql.connection.commit()

    return redirect(url_for("viewOrder"))

@app.route("/customer")
def customer():
    cursor= mysql.connection.cursor()
    cursor.execute("select * from customerTable")
    customer = cursor.fetchall()
    mysql.connection.commit()
    return render_template("customer.html",customer=customer) 


@app.route("/addCustomer")
def addCustomer():
    return render_template("addCustomer.html")


@app.route("/saveCustomer",methods=['POST','GET'])
def saveCustomer():
  
       customerId = request.form['customerId']
       customerName = request.form['customerName']
       customerPho = request.form['customerPho']
       customerAddr = request.form['customerAddr']
       customerEmail = request.form['customerEmail']
       customerFood = request.form['customerFood']
       customerQuan = request.form['customerQuan']
       customerPay = request.form['customerPay']

       cursor = mysql.connection.cursor()
       sql ="insert into customerTable(customerId,customerName,customerPho,customerAddr,customerEmail,customerFood,customerQuan,customerPay) values(%s,%s,%s,%s,%s,%s,%s,%s)"
       cursor.execute(sql,(customerId,customerName,customerPho,customerAddr,customerEmail,customerFood,customerQuan,customerPay))
       mysql.connection.commit()

       return redirect(url_for('customer'))

@app.route("/deleteCust/<int:customerId>")
def deleteCustomer(customerId):
    cursor=mysql.connection.cursor()
    sql="delete from customerTable where customerId =%s"
    cursor.execute(sql,(customerId,))
    mysql.connection.commit()

    return redirect(url_for("customer"))

@app.route("/editCust/<int:customerId>")
def editCustomer(customerId):
    cursor=mysql.connection.cursor()
    sql= "select * from customerTable where customerId=%s"
    cursor.execute(sql,(customerId,))
    customer = cursor.fetchone()
    mysql.connection.commit()
    return render_template("editCustomer.html",customer=customer)

@app.route("/updateCustomer",methods=["POST","GET"])
def updateCustomer():
    if request.method == "POST":

       customerId = request.form['customerId']
       customerName = request.form['customerName']
       customerPho = request.form['customerPho']
       customerAddr = request.form['customerAddr']
       customerEmail = request.form['customerEmail']
       customerFood = request.form['customerFood']
       customerQuan = request.form['customerQuan']
       customerPay = request.form['customerPay']

       cursor =mysql.connection.cursor()
       sql= "update customerTable set customerName=%s,customerPho=%s,customerAddr=%s,customerEmail=%s,customerFood=%s,customerQuan=%s,customerPay=%s where customerId=%s"
       cursor.execute(sql,(customerName,customerPho,customerAddr,customerEmail,customerFood,customerQuan,customerPay,customerId))
       mysql.connection.commit()

    return redirect(url_for("customer"))

@app.route("/delivery")
def delivery():
    cursor= mysql.connection.cursor()
    cursor.execute("select * from deliveryTable")
    delivery = cursor.fetchall()
    mysql.connection.commit()
    return render_template("delivery.html",delivery=delivery) 

@app.route("/addDelivery")
def addDelivery():
    return render_template("addDelivery.html")

@app.route("/saveDelivery",methods=['POST','GET'])
def saveDelivery():
  
       deliveryId= request.form['deliveryId']
       deliveryName = request.form['deliveryName']
       deliveryPho = request.form['deliveryPho']
       deliveryAddr = request.form['deliveryAddr']
       deliveryRider = request.form['deliveryRider']
       deliverySta = request.form['deliverySta']
       deliveryTime = request.form['deliveryTime']
       deliveryFee = request.form['deliveryFee']

       cursor = mysql.connection.cursor()
       sql ="insert into deliveryTable(deliveryId,deliveryName,deliveryPho,deliveryAddr,deliveryRider,deliverySta,deliveryTime,deliveryFee) values(%s,%s,%s,%s,%s,%s,%s,%s)"
       cursor.execute(sql,(deliveryId,deliveryName,deliveryPho,deliveryAddr,deliveryRider,deliverySta,deliveryTime,deliveryFee))
       mysql.connection.commit()

       return redirect(url_for('delivery'))

@app.route("/deleteDeli/<int:deliveryId>")
def deleteDelivery(deliveryId):
    cursor=mysql.connection.cursor()
    sql="delete from deliveryTable where deliveryId =%s"
    cursor.execute(sql,(deliveryId,))
    mysql.connection.commit()

    return redirect(url_for("delivery"))

@app.route("/editDeli/<int:deliveryId>")
def editDelivery(deliveryId):
    cursor=mysql.connection.cursor()
    sql= "select * from deliveryTable where deliveryId=%s"
    cursor.execute(sql,(deliveryId,))
    delivery = cursor.fetchone()
    mysql.connection.commit()
    return render_template("editDelivery.html",delivery=delivery)
   


@app.route("/updateDelivery",methods=["POST","GET"])
def updateDelivery():
    if request.method == "POST":
       
       deliveryId= request.form['deliveryId']
       deliveryName = request.form['deliveryName']
       deliveryPho = request.form['deliveryPho']
       deliveryAddr = request.form['deliveryAddr']
       deliveryRider = request.form['deliveryRider']
       deliverySta = request.form['deliverySta']
       deliveryTime = request.form['deliveryTime']
       deliveryFee = request.form['deliveryFee']

       

       cursor =mysql.connection.cursor()
       sql= "update deliveryTable set deliveryName=%s,deliveryPho=%s,deliveryAddr=%s,deliveryRider=%s,deliverySta=%s,deliveryTime=%s,deliveryFee=%s where deliveryId=%s"
       cursor.execute(sql,(deliveryName,deliveryPho,deliveryAddr,deliveryRider,deliverySta,deliveryTime,deliveryFee,deliveryId))
       mysql.connection.commit()

    return redirect(url_for("delivery"))

@app.route("/report")
def report():
    return render_template("report.html")

if __name__ == "__main__":
    app.run(debug=True)