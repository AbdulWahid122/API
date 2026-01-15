from flask import Flask,request,jsonify
import mysql.connector as conn

app=Flask(__name__)

# Function to connect to MYSQL

def get_db_connection():
    mydb = conn.connect(host='localhost', user='root', password='Wahid@619',database='wahid')

    return mydb

#POST API to insert a user
@app.route('/abc3',methods=['POST'])  #ispe dhyaan dena

#function to add user

def add_user():
        data=request.json
        Name = data.get('Name')
        Phone = data.get('Phone')
        Location = data.get('Location')

        if not Name or not Phone or not Location:
            return jsonify({"error":"Please provide Name,Phone,Location"}),400

        try:
            mydb=get_db_connection()
            cursor = mydb.cursor()
            # cursor.execute("insert into wahid.apitable1(Name,Phone,Location) values (%s,%s,%s)")

            sql="insert into apitable1 (Name, Phone, Location) values (%s, %s, %s)"
            # cursor.execute(sql,(Name,Phone,Location))
            values=(Name,Phone,Location)
            cursor.execute(sql,values)
            mydb.commit()
            cursor.close()
            return jsonify ({"message":"User added successfully!"}),201
        except Exception as e:
            return jsonify({"error":str(e)}),500

if __name__=='__main__':
    app.run()




















