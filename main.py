import phrasegen
import globals
import utils

from tkinter import filedialog

def main():
    print(f"PASSPHRASE GENERATOR v{globals.version}")
    print("-"*60)

    useDefaultFile = input("Use default words list?")
    if useDefaultFile == "no":
        fileName = filedialog.askopenfilename()
    else:
        fileName = globals.wordsFile
    length = utils.intInput("Enter passphrase length: ")
    delimiter = input("Enter delimiter (or press ENTER for default): ")
    if delimiter == "":
        delimiter = "-"
    input(phrasegen.generatePassphrase(fileName, length, delimiter))

try:
    main()
except KeyboardInterrupt:
    raise SystemExit