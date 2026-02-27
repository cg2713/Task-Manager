import subprocess
from datetime import date
dateString = date.today().strftime("%m-%d-%y")
# subprocess.run(["C:/Users/2713c/source/repos/printer_API/printer_API/bin/x64/Release/printer_API.exe", "TASK", "Test", "The Quick Brown Fox Jumps Over the Lazy Dog. Elite Dangerous is one of the best games out there at least for space. more detail more detail more detail.", "No Data", "Chris"])
# t = subprocess.run(["C:/Users/2713c/source/repos/printer_API/printer_API/bin/x64/Release/printer_API.exe"], capture_output=True)
# print(t.stdout)
dateString = date.today().strftime("%m-%d-%y")
print("test" + dateString)

dateString = date.today().strftime("%m-%d-%y")

datafile = f"history/history_{dateString}.json"

from flask import Flask, redirect, request, render_template, jsonify
import requests
from printerFunction import printRecord
import os
import json
from datetime import date
dateString = date.today().strftime("%m-%d-%y")

datafile = f"history/history_{dateString}.json"


def updateTime():
    global dateString, datafile, data
    dateString = date.today().strftime("%m-%d-%y")
    datafile = f"history/history_{dateString}.json"
    data = readFromFile()

def readFromFile():
    data = {"id":0, "log" : []}
    if os.path.isfile(datafile):
        with open(datafile, "r") as file:
            jsonData = json.load(file)
            data = jsonData
    return data

def saveToFile():
    global data
    with open(datafile, "w") as file:
        json.dump(data, file, indent=4)

app = Flask(__name__)
updateTime()


# app.config['SERVER_NAME'] = 'myapp.local:5000' 
# app.config['TEMPLATE'] = './template'



@app.route("/api/gettasklog", methods=["GET"])
def getLog():
    # print("here is the data: ",jsonify(data["log"]))
    return jsonify(data["log"])

@app.route("/")
def home():
    return redirect("/recordMaker")

# json_data = request.get_json() # For JSON data sent via fetch/XMLHttpRequest
@app.route("/recordMaker", methods=["POST","GET"])
def recordMaker():
    updateTime()
    if request.method == 'POST':
        formdata = request.form
        subject = formdata["subject"]
        description = formdata["description"]
        assigned = formdata["assigned"]
        global data
        data["id"] += 1
        
        status = printRecord("TASK", subject=subject, description=description, assigned=assigned, id=data["id"])
        print("the status code: ",status)
        if subject != "test":
            data["log"].append({"subject" : subject, "description" : description, "assigned" : assigned, "id" : data["id"]})
            saveToFile()
        else:
            data["id"] -= 1
        return render_template("html/task.html", status=status)
    else:
        return render_template("html/task.html")



if __name__ == "__main__":
    app.run(host='10.0.0.73', port=5000, debug=True) 