import ui
import datatype
import passgen
import globals
import settings

try:
    import pyperclip
    pyperclipMissing = False
except ModuleNotFoundError:
    pyperclipMissing = True


def main():
    
    # Set default settings
    upper = lower = numbers = symbols = True
    length = 12

    # Generate a new password
    newPassword = True

    # generate password
    while True:
        ui.clearScreen()

        # Generate password
        if newPassword:
            pw = passgen.generatePassword(upper, lower, numbers, symbols, length)

        # Print password
        ui.header(f"Password = {pw}", end="")

        # Prompt for next action
        action = ui.inputField("Press ENTER to regenerate\nOR type copy / settings / exit").lower()

        # If no input, generate a new password
        if action == "":
            newPassword = True
            pass

        # Allow entering first letter of command
        # Copy command
        elif action[0] == "c":
            newPassword = False
            if not(pyperclipMissing):
                pyperclip.copy(pw)
                ui.inputField("Password copied to clipboard. Press ENTER to continue")
            else:
                print("Pyperclip required.")

        # Settings command
        elif action[0] == "s":
            newPassword = True
            upper, lower, numbers, symbols, length = settings.createSettings()

        # Exit command
        elif action[0] == "e":
            break
        else:
            newPassword = False
            ui.inputField("Invalid command. Press ENTER to continue")

try:
    main()
except KeyboardInterrupt:
    raise SystemExit