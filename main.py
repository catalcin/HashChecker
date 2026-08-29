import tkinter as tk
from tkinter import filedialog, messagebox
import hashlib

#Wether to show or not show logs
logs = False

class HashCheckerApp():
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Hash Checker")
        self.root.geometry("300x400")
        self.root.resizable(False, False)
        
        label = tk.Label(self.root, text="Hash Checker", font=('Arial', 32), padx=250, pady=25, anchor="center")
        label.pack()
        
        hashInputLabel = tk.Label(self.root, text="Type hash", font=('Arial', 13)).pack()
        hashInput = tk.Entry(self.root, width=50)
        hashInput.pack()
        
        status = tk.Label(self.root, text="Status:\nNo file selected.")
        status.pack(pady=10)
        
        selectFile = tk.Button(self.root, text="Select file", height=2, command=lambda: self.getFileDir(status)).pack()
        
        button = tk.Button(
            self.root, text="Check", width=20, height=3,
            command=lambda: self.checkHash(self.fileDir, hashInput.get(), status))
        button.pack(pady=40)
        
        self.root.mainloop()
    
    def makeResultWindow(self, condition):
        match condition:
            case True:
                messagebox.showinfo("Correct Hash", f"The hash is correct!\nHash: {self.fileHash}")
            case False:
                messagebox.showwarning("Incorrect Hash", f"The hash is incorrect!\nHash: {self.fileHash}")
    
    def getFileDir(self, label):
        self.fileDir = filedialog.askopenfilename(
            title="Select a file",
            initialdir="/",
        )
        self.fileName = self.fileDir[self.fileDir.rindex('/') + 1:]
        label.config(
            text=f'Status:\nSelected file: {self.fileName}')
        print(self.fileDir, self.fileName)
    
    def checkHash(self, inpFileDir, hash, label):
        with open(inpFileDir, 'rb') as inpf:
            self.fileHash = hashlib.file_digest(inpf, 'sha256').hexdigest()
            print(f'{self.fileHash} = {hash}')
        if self.fileHash == hash:
            label.config(text=f'Status:\nCORRECT Hash!\nSelected file: {self.fileName}')
            self.makeResultWindow(True)
            return True
        label.config(text=f'Status:\nINCORRECT Hash!\nSelected file: {self.fileName}')
        self.makeResultWindow(False)
        return False
    
def main():
    HashChecker = HashCheckerApp()
        
if __name__ == "__main__":
    main()