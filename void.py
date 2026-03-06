import json, os
import datetime as dt
import argparse

filePath = "task.json"
datas = []

def loadData():
    if os.path.exists(filePath):
        with open(filePath, 'r') as f:
            datas = json.load(f)
    else:
        datas = []
    return datas

def saveJsonFile(data):
    with open(filePath, "w") as file:
        json.dump(data, file, indent= 4)

def addNewTask(description : str):
    datas = loadData()
    id = len(datas) + 1
    createdTime = dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    datas.append({"id": id, "description":description, "status":"todo", "createdAt": createdTime, "updatedAt": createdTime})
    saveJsonFile(datas)
    return id

def updateTask(id : int, description: str):
    datas = loadData()
    if id <= len(datas):
        datas[id - 1]["description"] = description
        datas[id - 1]["updatedAt"] = dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        saveJsonFile(datas)
        return 0
    else:
        return 1

def deleteTask(id : int):
    datas : list = loadData()
    if id <= len(datas) and id > 0:
        datas.pop(id - 1)
        for i in range(id-1, len(datas)):
            datas[i]["id"] = i + 1
        saveJsonFile(datas)
        return 0
    else:
        return 1

def markInProgress(id : int):
    datas = loadData()
    if id > 0 and id <= len(datas):
        datas[id - 1]["status"] = "in-progress"
        saveJsonFile(datas)
        return 0
    else:
        return 1

def markDone(id : int):
    datas = loadData()
    if id > 0 and id <= len(datas):
        datas[id - 1]["status"] = "done"
        saveJsonFile(datas)
        return 0
    else:
        return 1

def printList(status : str = "all"):
    datas = loadData()
    for data in datas:
        if(data["status"] == status or status == "all"):
            print(f"{data['id']}: {data['description']} status: {data['status']} createdTime : {data['createdAt']} updatedTime: {data['updatedAt']}")

def main():
    deleteTask(2)

if __name__ == "__main__":
    main()