import os
import shutil
import pandas as pd
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import filedialog, messagebox
Test_folder=""
data=[]
global df
def select_folder():
    global Test_folder
    Test_folder=filedialog.askdirectory()
    if Test_folder:
        messagebox.showinfo("Selected Folder",f"Selected folder: {Test_folder}")
def organize_files():
    global data
    if not Test_folder:
        messagebox.showwarning("No Folder Selected","Please select a folder first.")
        return
    folder=Test_folder
    data=[]
    doc_path=os.path.join(folder,"Documents")
    img_path=os.path.join(folder,"Images")
    vid_path=os.path.join(folder,"Videos")
    os.makedirs(doc_path,exist_ok=True)
    os.makedirs(img_path,exist_ok=True)
    os.makedirs(vid_path,exist_ok=True)

    if not os.path.exists(folder):
        os.makedirs(folder)
        #print(f"Created Directory:{folder}")
    else:
        #print("Files inside directory: ")
        for file in os.listdir(folder):
            full_path=os.path.join(folder,file)
            if os.path.isfile(full_path):
                if os.path.isdir(full_path):
                    continue
                
                size=os.path.getsize(full_path)
                name,ext=os.path.splitext(file)
                ext=ext.replace(".","")
                #print(f"{i+1}. {name}-type: {ext} - size: {size} bytes")
                if ext in ("pdf","docx"):
                    category="Documents"
                    destination=os.path.join(doc_path,file)
                elif ext in ("mp4",):
                    category="Videos"
                    destination=os.path.join(vid_path,file)
                elif ext in ("jpg"):
                    category="Images"
                    destination=os.path.join(img_path,file)
                else:
                    category="Others"
                    continue
                shutil.move(full_path,destination)
                data.append({
                    "name":name,
                    "type":ext,
                    "size":size,
                    "category":category
                    })
            status.config(text="Files organized successfully!")
def show_analysis():
    global df
    if not Test_folder:
        messagebox.showwarning("No Folder Selected","Please select a folder first.")
        return
    folder=Test_folder

    df=pd.DataFrame(data)
    print(df)
    #if not df.empty:
    count=df["category"].value_counts()
        #print(count)
    size_sum=df.groupby("category")["size"].sum()
        #print(size_sum)
    #else:
        #print("DataFrame is empty, no files were categorized.")
      
      
    count.plot(kind="bar")
    plt.xlabel("Category")
    plt.ylabel("Count")
    plt.title("File Category Distribution")
    plt.show()
    count.plot(kind="pie",autopct="%1.1f%%")
    plt.title("File Category Distribution")
    plt.show()
    size_sum.plot(kind="bar")
    plt.ylabel("Size (bytes)")
    plt.xlabel("Category")
    plt.title("File Size Distribution")
    plt.show()
root=tk.Tk()
root.title("File Organizer")
root.geometry("400x200")
tk.Label(root,text="File Organizer",font=("Arial",16)).pack(pady=10)
tk.Button(root,text="Select Folder",command=select_folder).pack(pady=10)
tk.Label(root,text="No folder selected",wraplength=400).pack(pady=5)
tk.Button(root,text="Organize Files",command=organize_files).pack(pady=10)
tk.Button(root,text="Show Analysis",command=show_analysis).pack(pady=10)
status=tk.Label(root,text="",fg="green")
status.pack(pady=10)
root.mainloop()
