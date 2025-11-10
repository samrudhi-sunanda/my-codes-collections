'''
9,10)Create a Student Record Management System using linked list
• Use a singly/doubly linked list to store student data (Roll No, Name, Marks).
• Perform operations: Add, Display, Delete, Update ,search,sort.
• Display records in ascending/descending order based on marks or roll number.
'''
students = {}

while True:
    ch = input("1.Add 2.Display 3.Delete 4.Update 5.Search 6.Exit: ")
    
    if ch=='1':
        r = input("Roll: "); n = input("Name: "); m = input("Marks: ")
        students[r] = {'name': n, 'marks': m}
        print(f"{n} added.")
        
    elif ch=='2':
        print("Roll\tName\tMarks")
        for r, s in students.items():
            print(r, s['name'], s['marks'])
            
    elif ch=='3':
        r = input("Roll to delete: ")
        if r in students: del students[r]; print(f"{r} deleted.")
        else: print("Not found")
        
    elif ch=='4':
        r = input("Roll to update: ")
        if r in students:
            n = input("New Name (blank skip): ")
            m = input("New Marks (blank skip): ")
            if n: students[r]['name']=n
            if m: students[r]['marks']=m
            print(f"{r} updated.")
        else: print("Not found")
        
    elif ch=='5':
        r = input("Roll to search: ")
        if r in students: print(r, students[r])
        else: print("Not found")
        
    elif ch=='6': break
    else: print("Invalid")
