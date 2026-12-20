import os
import shutil

#jis folder ko saf krna hy oska name
folder_path = r"C:\Users\Subhan Computers\Desktop\File_Organizer_Project\messy folder"

#Files ki category aur uniki extensions 
file_types = {
    "Images" : [".jpg", ".jpeg", ".png", ".gif"],
    "Documents" : [".pdf", ".doc", ".docx", ".txt"],
    "Videos" : [".mp4", ".mkv", ".mov"],
    "Audio" : [".mp3", ".wav", ],
    "Code"  : [".py", ".html", ".css", ".js"],

}

def organizer_and_rename(path):
    if not os.path.exists(path):
        print(f"The folder '{path}' does not exist.")
        


    count = 1
    for filename in os.listdir(path):
        file_path = os.path.join(path, filename)

        #agr ya folder hy to usko skiped kar do
        if os.path.isdir(file_path):
            continue

        #File ki extension ko check krna 
        _, ext = os.path.splitext(filename)
        ext = ext.lower()


        moved = False
        for category, extentions in file_types.items():
            if ext in extentions:
                category_folder = os.path.join(path, category)
                os.makedirs(category_folder, exist_ok=True)


                #Naya saf naam dena
                new_name = f"{category}_{count}{ext}"
                new_path = os.path.join(category_folder, new_name)


                shutil.move(file_path, new_path)
                print(f"Moved & Renamed: {filename}->{category}/{new_name}")
                count += 1
                moved = True
                break


            #agar koi file asi ho jo list m nahi ha to osko other ma dal do
            if not moved:
                other_folder = os.path.join(path, "Others")
                os.makedirs(other_folder,exist_ok=True)
                new_name = f"Others_{count}{ext}"
                new_path = os.path.join(other_folder, new_name)
                shutil.move(file_path, new_path)
                print(f"Moved & Renamed: {filename}->{other_folder}/{new_name}")
                count += 1


        print("\nkaam mukammal or sari files orgnized ho gayi or rename hogi")
        #Script ko chlayein
if __name__ == "__main__":
    print("Start")
    organizer_and_rename(folder_path)
    




