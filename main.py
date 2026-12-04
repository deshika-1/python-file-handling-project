from pathlib import Path
import os

def createfile():
    try:
        name=input("Please tell your file name:- ")
        path=Path(name)
        if not path.exists():
            with open(path,"w") as f:
                data=input("What you want to write:-")
                f.write(data)
            print("File created successfully")
        else:
            print("Error file name already exists")
    except Exception as err:
        print(f"an error occured as {err}")

def readfile():
    try:
        name= input("please tell your file name;- ")
        path=Path(name)
        if path.exists():
            with open(path,"r") as f:
                content=f.read()
                print(f"Your file content is\n {content}")
        else:
            print("error no such file exists.")
    except Exception as err:
        print(f"An error has occured as {err}")

def updatefile():
    try:
        name=input("Please tell your file name:- ")
        path=Path(name)
        if path.exists():
            print("Operations")
            print("1. Renaming the file")
            print("2. Appending the content")
            print("3. Overwriting the file")

            choice=int(input("Enter your options:- "))
            if choice==1:
                newname=input("Tell your file new name")
                new_path=Path(newname)
                if not new_path.exists():
                    path.rename(new_path)
                    print("Renamed successflly")
                else:
                    print("File already exists")
        
            elif choice==2:
                with open(path,"a") as f:
                    data=input("What do you want to append:-")
                    f.write(" \n"+data)
                    print("Successfully appended")
        
            elif choice==3:
                with open(path,"w") as f:
                    data=input("What do you want to overwrite:-")
                    f.write(" \n"+data)
                    print("Successfully overwritten")
    except Exception as err:
        print(f"An Error has occured as {err}")

def deletefile():
    try:
        name=input("Please tell your file name")
        path=Path(name)
        if path.exists():
            path.unlink()
            print("File deleted successfully")
        else:
            print("Error no such file exists")
    except Exception as err:
        print(f"An error has occured as {err}")

print("press 1 for creating a file")
print("press 2 for reading a file")
print("press 3 for updating a file")
print("press 4 for deleting a file")

a=int(input("\ntell your response :- "))

if a==1:
    createfile()
if a==2:
    readfile()
if a==3:
    updatefile()
if a==4:
    deletefile()