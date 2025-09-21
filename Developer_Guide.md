# Developer Guide: CortexFile - Email Attachment Organizer

## 1. Project Architecture

The CortexFile application is built on a modular architecture that separates the user interface (UI) from the core application logic. This design promotes maintainability, scalability, and testability.

-   **UI Layer (`ui/`):** This layer is responsible for all user interactions. It is built using PySide6 and Qt Designer. The UI is designed to be a thin layer that delegates all business logic to the core layer.
-   **Core Layer (`core/`):** This layer contains the application's business logic. It is responsible for all interactions with the email server, file system, and other external resources. The core layer is designed to be independent of the UI, which means it could be used with a different UI (e.g., a command-line interface) with minimal changes.
-   **Main Entry Point (`main.py`):** This script is responsible for initializing the application, loading the configuration, and launching the UI.

### Design Patterns

-   **Model-View-Controller (MVC) variant:** The application loosely follows an MVC-like pattern, where the `core` modules act as the model, the `ui` modules act as the view, and the event handlers in the `gui.py` file act as the controller.
-   **Singleton-like Configuration:** The configuration is loaded once at startup and passed to the main window, which then distributes it to the core components as needed.

## 2. Modules and Classes

### 2.1. `main.py`

This is the entry point of the application. It performs the following tasks:

1.  Sets the application's AppUserModelID for Windows.
2.  Initializes the `QApplication`.
3.  Loads the `config.json` file.
4.  If the setup has not been completed, it launches the `SetupWizard`.
5.  Initializes and shows the `MainWindow`.
6.  Enters the application's main event loop.

### 2.2. `ui/` Directory

This directory contains all the UI-related files.

-   **`design.ui`, `add_rule_dialog.ui`, `setup_wizard.ui`:** These are XML files created with Qt Designer that define the layout and widgets of the main window, the add/edit rule dialog, and the setup wizard, respectively.
-   **`gui.py`:** This module contains the `MainWindow` class, which is the main window of the application. It is responsible for:
    -   Loading the UI from the `.ui` files.
    -   Connecting UI signals (e.g., button clicks) to the appropriate slots (event handlers).
    -   Instantiating the core components (`EmailHandler`, `Organizer`, etc.).
    -   Managing the application's state.
-   **`wizard.py`:** This module contains the `SetupWizard` class, which guides the user through the initial setup process.

### 2.3. `core/` Directory

This directory contains the core logic of the application.

#### `email_handler.py`

-   **`EmailHandler` class:** This class is responsible for all interactions with the IMAP email server.
    -   `connect(email_addr, password)`: Connects to the IMAP server and logs in.
    -   `list_folders()`: Returns a list of all folders in the email account.
    -   `search_messages(folders, criteria)`: Searches for messages in the specified folders that match the given criteria.
    -   `fetch_message_details(folder_name, msg_id)`: Fetches the `From`, `Subject`, and `Date` headers for a given message.
    -   `download_attachments(folder, msg_id, download_dir)`: Downloads all attachments from a given message.
    -   `delete_messages(folder, message_ids)`: Deletes the specified messages from a folder.
    -   `move_message(msg_id, source_folder, destination_folder)`: Moves a message from one folder to another.

#### `organizer.py`

-   **`Organizer` class:** This class is responsible for organizing the downloaded attachments based on the rules defined by the user.
    -   `load_rules(rules_file)`: Loads the rules from the `rules.json` file.
    -   `organize(downloaded_files_metadata)`: Iterates through the downloaded files and applies the first matching rule.
    -   `_match_rule(file_meta, rule)`: Checks if a file matches a given rule.
    -   `_apply_action(filename, rule)`: Applies the action defined in a rule to a file (move, copy, rename, extract).
    -   `_organize_by_default(filename)`: If no rules match, this method organizes the file into a default folder structure.

#### `scheduler.py`

-   **`Scheduler` class:** This class uses a `QTimer` to trigger the organization process at regular intervals.
    -   `set_interval(interval_minutes)`: Sets the interval for the scheduler.
    -   `start()`: Starts the scheduler.
    -   `stop()`: Stops the scheduler.

#### `report_generator.py`

-   **`ReportGenerator` class:** This class is responsible for generating reports of the organization process.
    -   `generate_txt_report(report_details)`: Generates a plain text report.
    -   `generate_pdf_report(report_details)`: Generates a PDF report using the `reportlab` library.

#### `utils.py`

-   This module contains utility functions for logging and safe printing of Unicode characters.

## 3. Development and Maintenance

-   **UI Changes:** To make changes to the UI, it is recommended to use Qt Designer to edit the `.ui` files. Then, you can use the `pyside6-uic` tool to convert the `.ui` file to a Python file, or you can load the `.ui` file directly at runtime, as is currently done in the application.
-   **Adding New Actions:** To add a new action to the organizer (e.g., "compress"), you would need to:
    1.  Update the `_apply_action` method in the `Organizer` class to handle the new action type.
    2.  Update the UI to allow the user to select the new action when creating a rule.
-   **Adding New Email Providers:** The application is designed to work with any IMAP-compliant email provider. To add a new provider to the setup wizard's dropdown, you can edit the `providers.json` file.
