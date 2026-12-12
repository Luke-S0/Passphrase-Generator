def intInput(message):
    while True:
        try:
            result = int(input(message))
            break
        except ValueError:
            print("You must give a number")

    return result