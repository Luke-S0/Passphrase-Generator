import phrasegen
import globals
import utils

def main():
    print(f"PASSPHRASE GENERATOR v{globals.version}")
    print("-"*60)
    length = utils.intInput("Enter passphrase length: ")
    delimiter = input("Enter delimiter (or press ENTER for default): ")
    if delimiter == "":
        delimiter = "-"
    input(phrasegen.generatePassphrase(globals.wordsFile, length, delimiter))

try:
    main()
except KeyboardInterrupt:
    raise SystemExit