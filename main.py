import phrasegen


def main():
    input(phrasegen.generatePassphrase(4))

try:
    main()
except KeyboardInterrupt:
    raise SystemExit