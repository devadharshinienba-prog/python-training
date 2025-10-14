while True:
    user = input("welcome to chat:")
    user=  ["bye ", "exit", "quit","hi","hello","welcome"]
    if user == "hi":
        print("hi...good morning")
    elif user == "hello":
        print("hello!! how are you")
    elif user == "bye":
        
        print("thank you!! ")
    elif user == quit:
        print("visit again ...")
        break
    else:
        print("how can i help you")