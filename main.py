import phrasegen


def main():
    print("PASSPHRASE GENERATOR V1.0.0")
    print("-"*60)
    length = int(input("Enter passphrase length: "))
    delimiter = input("Enter delimiter (or press ENTER for default): ")
    if delimiter == "":
        delimiter = "-"
    input(phrasegen.generatePassphrase(length, delimiter))

try:
    main()
except KeyboardInterrupt:
    raise SystemExit