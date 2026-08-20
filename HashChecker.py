import tkinter as tk
from tkinter import filedialog
import hashlib

class HashCheckerApp():
    def __init__(self):
        self.root = tk.Tk()
        self.root.geometry("500x500")
        self.root.resizable(False, False)
        label = tk.Label(self.root, text="Hash Checker", font=('Arial', 32), padx=250, pady=25, anchor="center")
        label.pack()
        hashInput = tk.Entry(self.root, width=50)
        hashInput.pack()
        selectFile = tk.Button(self.root, text="Select file", height=2, command=self.getFileDir).pack()
        button = tk.Button(self.root, text="Click me, nigger", width=20, height=3, command=lambda: self.checkHash(self.fileDir, hashInput.get())).place(x=250, y=250, anchor="center")
        
        
        self.root.mainloop()
    
    def getFileDir(self):
        self.fileDir = filedialog.askopenfilename(
            title="Select a file",
            initialdir="/",
        )
        print(self.fileDir)
    
    def checkHash(self, inpFileDir, hash):
        with open(inpFileDir, 'rb') as inpf:
            filehash = hashlib.file_digest(inpf, 'sha256').hexdigest()
            print(f'{filehash} = {hash}')
        if filehash == hash:
            return True
        return False
    
def Main():
    HashChecker = HashCheckerApp()
        
if __name__ == "__main__":
    Main()