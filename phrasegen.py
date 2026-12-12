import secrets
import string

def generatePassphrase(length, delimiter):
    with open("words.txt", "r") as f:
        words = f.read().splitlines()

    passphrase = ""
    for i in range(length):
        passphrase += secrets.SystemRandom().choice(words)
        if i != length-1:
            passphrase += delimiter
    return passphrase