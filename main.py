import os
folderPath = input("enter the path of the folder that includes the files: ")
while(True):
    try:
        fileList = os.listdir(folderPath)
    except WindowsError:
        print("something went wrong make sure you enter a correct path for a folder")
        folderPath = input("enter the path of the folder including the files: ")
    else:
        break
keyWord = input("Enter the keyword that you want to look for (any file containing the keyword will be renamed): ")
newName = input("Enter the new file name without extension (if there are multiple files a number will be added next to the name): ")
found = False
for file in fileList:
    count = 1
    if(keyWord in file):
        found = True
        oldPath = os.path.join(folderPath, file)
        extension = os.path.splitext(oldPath)[1]
        try: 
            newPath = os.path.join(folderPath, newName + extension)
            os.rename(oldPath, newPath)
        except WindowsError:
            while(True):
                try:
                    newPath = os.path.join(folderPath, newName + " " + str(count) + extension)
                    os.rename(oldPath, newPath)
                except WindowsError:
                    count += 1  
                else:
                    break
if(not found):
    print("no files contain the keyword in the specified folder")