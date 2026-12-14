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

def loadDefaults():
    fileName = globals.wordsFile
    length = globals.length
    delimiter = globals.delimiter

    return fileName, length, delimiter

def main():
    fileName, length, delimiter = loadDefaults()

    print(f"PASSPHRASE GENERATOR v{globals.version}\nPress ENTER to generate a new passphrase")
    print("-"*60)
    while True:
        passphrase = phrasegen.generatePassphrase(fileName, length, delimiter)

        print(passphrase)
        command = input("> copy, settings, exit\n")
        if command == "exit":
            raise SystemExit
        elif command == "settings":
            fileName, length, delimiter = settings()
        elif command == "copy":
            print("Not implemented")
    
try:
    main()
except KeyboardInterrupt:
    raise SystemExit