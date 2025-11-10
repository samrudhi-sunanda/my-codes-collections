doc = " " 
undo_stack = []
redo_stack = []

def make_changes():
    global doc, undo_stack, redo_stack
    new_text = input("enter new text :")
    undo_stack.append(doc)
    redo_stack.clear()
    doc = new_text
    print("CHANGES APPLIED SUCCESSFULLY.")

def undo():
    global doc, undo_stack, redo_stack
    if undo_stack:
        redo_stack.append(doc)
        doc=undo_stack.pop()
        print("undo done")
    else:
        print("no action for undo.")

def redo():
    global doc, undo_stack, redo_stack
    if redo_stack:
        undo_stack.append(doc)
        doc=redo_stack.pop()
        print("redo done.")
    else:
        print("no action for redo.")

def display():
    print("the text doc : ")
    print(f" '{doc}'")
    print("-"*40)

while True:
    print("text editor")
    print("1.make changes:")
    print("2.undo")
    print("3.redo")
    print("4.display")
    print("5.exit")
    choice=input("enter yout choice: ")

    if choice == '1':
        make_changes()
    elif choice == '2':
        undo()
    elif choice == '2':
        redo()
    elif choice == '3':
        display()
    elif choice == '5':
        print("exiting program.")
        break
    else:
        print("invalid choice.")
            