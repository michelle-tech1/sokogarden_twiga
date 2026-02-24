# the flask application
# import flask
from flask import *
import pymysql
app = Flask(__name__)
@app.route('/api/signup',methods=['POST']) 
def signup():
    # extract values posted by the user
    username = request.form['username']
    email = request.form['email']
    password = request.form['password']
    phone = request.form['phone']
    # connection DB
    connection = pymysql.connect(host='localhost',user='root',password='',database='dailyyoughurts_twiga')
    # create a cursor to initialize the connection
    cursor = connection.cursor()
    # write sql query
    sql ='INSERT INTO users(username,email,password,phone)values(%s,%s,%s,%s)'

    # prepare data to replace the place holders
    data =(username,email,password,phone)
    # execute the data and the sql using cursor
    cursor.execute(sql,data)
    # commit./save changes to the database
    connection.commit()

    return jsonify({'success' : 'Thanks for joining'})

if __name__ == '__main__':

    app.run(debug=True)


