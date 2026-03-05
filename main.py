import json, os
import datetime as dt

filePath = "task.json"
datas = []

def loadData():
    if os.path.exists(filePath):
        with open(filePath, 'r') as f:
            datas = json.load(f)
    else:
        with open(filePath, "a") as f:
            datas = json.load(f)
    return datas

def saveJsonFile(data):
    with open(filePath, "w") as file:
        json.dump(data, file, indent= 4)

def addNewTask(taskName : str):
    index = len(datas) + 1
    createdTime = dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    datas.append({"id": index, "description":taskName, "status":"todo", "createdAt": createdTime, "updatedAt": createdTime})
    return 0

def finishTask(id : int):
    find = False
    for data in datas:
        if(id == data["id"]):
            data["status"] = "done"
            find = True
    if find == False:
        print("Can't find this task")

def printList():
    for data in datas:
        if(data["status"] == "todo"):
            print(f"{data['id']}: {data['description']} createdTime : {data['createdAt']}")
        
datas = loadData()
addNewTask("taskTest")
printList()
print()
saveJsonFile(datas)