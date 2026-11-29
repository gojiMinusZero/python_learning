import random
responces=["acceptabple",
           "indubitably",
           "i refuse",
           "silence!",
           "that is not destined",
           "very doubtful",
           "absolutley not",
           "nooooooooooooooooooooo!"]


while True:
    question=input("ask the magic hots ball a question (type 'exit' to exit):")
    if question.lower()=='exit':
        print("leaving the nexus, have a nice trip! BWAHAHAHAHAHA")
        break
    else:
        print("magic hots ball says:",random.choice(responces))