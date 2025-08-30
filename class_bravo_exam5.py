import exam_functions

#5a
# goalkeepersDiveDirection = input("Enter goalkeepersDiveDirection:").lower()
# shootersKickDirection = input("Enter shootersKickDirection:").lower()
# direction = exam_functions.footballGame(goalkeepersDiveDirection,shootersKickDirection)

#5b
Class_B = {
    "Student1" : {
        "Name" : "Glory",
        "Age" : 18,
        "Major" : "UI/UX",
        "Gender" : "Female"
    },
    "Student2" : {
        "Name" : "Emmanuel",
        "Age" : 15,
        "Major" : "PYTHON",
        "Gender" : "Male"
    },
    "Student3" : {
        "Name" : "Precious",
        "Age" : 19,
        "Major" : "JAVASCRIPT",
        "Gender" : "Male"
    },
    "Student4" : {
        "Name" : "Joshua",
        "Age" : 20,
        "Major" : "GRAPHICS DESIGN",
        "Gender" : "Male"
    },
}
print(Class_B["Student1"]["Name"])
print(Class_B["Student1"]["Age"])
print(Class_B["Student4"])
Class_B["Student1"]["N/A"] = 8122468182
Class_B["Student2"]["N/A"] = 9034571267
Class_B["Student3"]["N/A"] = 7052378381
Class_B["Student4"]["N/A"] = 9172749828
Class_B["Student1"]["Age"] = 58
Class_B["Student2"]["Major"] = "HTML"
Class_B["Student3"]["Gender"] = "Female"
del Class_B["Student2"]
Class_B["Student4"].pop("Age")
print(Class_B)