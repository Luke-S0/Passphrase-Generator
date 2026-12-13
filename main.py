import phrasegen
import globals
import utils

from tkinter import filedialog

def settings():
    fileName = filedialog.askopenfilename(
        title="Choose a words list file", 
        filetypes=globals.supportedWordsListFileTypes
    )
    if fileName == "":
        fileName = globals.wordsFile
    length = utils.intInput("Enter passphrase length: ")
    delimiter = input("Enter delimiter (or press ENTER for default): ")
    if delimiter == "":
        delimiter = "-"

    return fileName, length, delimiter

def main():
    print(f"PASSPHRASE GENERATOR v{globals.version}")
    print("-"*60)
    fileName, length, delimiter = settings()
    input(phrasegen.generatePassphrase(fileName, length, delimiter))
    
try:
    main()
except KeyboardInterrupt:
    raise SystemExit