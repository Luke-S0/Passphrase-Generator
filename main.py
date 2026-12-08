import phrasegen


def main():
    length = int(input("Enter passphrase length: "))
    input(phrasegen.generatePassphrase(length))

try:
    main()
except KeyboardInterrupt:
    raise SystemExit