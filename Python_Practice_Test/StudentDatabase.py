from streamlit import json


students =[{
    "Name" : "Rahul",
    "Age" : 21 ,     
    "City" : "Bhopal",
    "Marks": 85 
    },
    {
    "Name" : "Gyanendra",
    "Age" : 24 ,     
    "City" : "Betul",
    "Marks": 76 
    },
    {
    "Name" : "Navin",
    "Age" : 19 ,     
    "City" : "Basner",
    "Marks": 70 
    },
    {
    "Name" : "Nitin",
    "Age" : 23 ,     
    "City" : "Bhopal",
    "Marks": 80 
    }
]

with open("students.json","w") as f :
    json.dump(students,f, indent=4) 

try :
    with open("student.json" ,"r") as f :
        data = json.load(f)

    for s in data :
        if s["Marks"] >= 75 :
            print(s)
except FileNotFoundError :
    print("File not found.")