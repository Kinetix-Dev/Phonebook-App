from flask import Flask, render_template, request
import sqlite3
import os.path

currentdirectory = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(currentdirectory, 'phonebook.db')

os.getcwd()

app = Flask(__name__)

@app.route('/')
def main():
    return render_template('phonebook.html')

@app.route('/', methods = ['POST'])
def phonebook():
    name = request.form['Name']
    phonenumber = request.form['Phonenumber']
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()
    cursor.execute('INSERT INTO Phnbook VALUES(?, ?)', (name, phonenumber))
    connection.commit()
    connection.close()
    return render_template('phonebook.html')

@app.route("/resultpage", methods = ['GET'])
def resultpage():
    try:
        if request.method == 'GET':
            headings = ("Name", "Phone Number")
            name = request.args.get('Name')
            if not name:
                return render_template('resultpage.html', result=[], headings=headings)
            connection = sqlite3.connect(db_path)
            cursor = connection.cursor()
            result = cursor.execute('SELECT name, phonenumber from Phnbook WHERE Name LIKE ?',('%' + name + '%',))
            result = result.fetchall()
            return render_template('resultpage.html', result = result, headings = headings)
    except Exception as e:
        return render_template('resultpage.html', result = '', headings = '')
        print(e)

if __name__ == '__main__':
    app.run(debug=True)