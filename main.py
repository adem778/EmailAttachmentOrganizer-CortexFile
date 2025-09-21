import sys
import json
import ctypes
from PySide6.QtWidgets import QApplication, QDialog
from ui.gui import MainWindow
from ui.wizard import SetupWizard

CONFIG_FILE = "config.json"

def main():
    # Set the AppUserModelID for Windows to ensure the app name is displayed correctly in notifications
    myappid = u'CortexFile.EmailOrganizer.1.0' # arbitrary string
    ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)

    app = QApplication(sys.argv)
    app.setApplicationName("CortexFile")
    app.setApplicationDisplayName("CortexFile")
    
    config = {}
    try:
        with open(CONFIG_FILE, 'r') as f:
            config = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        pass

    if not config.get("setup_complete", False):
        wizard = SetupWizard(config_file=CONFIG_FILE)
        if wizard.exec() == QDialog.Accepted:
            try:
                with open(CONFIG_FILE, 'r') as f:
                    config = json.load(f)
            except (FileNotFoundError, json.JSONDecodeError):
                # If the config is still not found, exit
                sys.exit(1)
        else:
            # Exit if the wizard is cancelled
            sys.exit(0)

    main_window = MainWindow(config=config)
    main_window.show()

    # If setup was just completed, try to log in automatically
    if not config.get("setup_complete", False):
        main_window.login()

    sys.exit(app.exec())

if __name__ == '__main__':
    main()