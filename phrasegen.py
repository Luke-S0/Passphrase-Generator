import secrets

def generatePassphrase(fileName, length, delimiter):
    with open(fileName, "r") as f:
        words = f.read().splitlines()

    passphrase = ""
    for i in range(length):
        passphrase += secrets.SystemRandom().choice(words)
        if i != length-1:
            passphrase += delimiter
    return passphrase