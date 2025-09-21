# Program Report: CortexFile - Email Attachment Organizer

## 1. Introduction

### 1.1. Program Objective

CortexFile is a robust desktop application developed to streamline and automate the management of email attachments. The primary objective of the program is to provide users with a powerful tool to connect to their email accounts, automatically download attachments based on a set of user-defined rules, and organize these attachments into a structured folder system on their local machine.

### 1.2. Scope

The program is designed for individuals and professionals who receive a large number of email attachments and require an efficient way to manage them. It supports any email provider that offers IMAP access. The application is cross-platform and can be run on any operating system that supports Python and the required dependencies.

## 2. Features and Functionalities

### 2.1. Core Features

- **Email Account Management:**
    - Securely connect to multiple email accounts using IMAP.
    - Store account credentials securely using the system's keyring.
- **Rule-Based Organization:**
    - Create and manage a set of rules to filter emails.
    - Rules can be based on the sender's email address, the email subject, and the date range.
    - Combine multiple conditions in a single rule using `AND` or `OR` logic.
- **Automated Actions:**
    - **Move:** Move attachments to a specified folder.
    - **Copy:** Copy attachments to a specified folder.
    - **Rename:** Rename and move attachments to a specified folder.
    - **Extract:** Extract the contents of ZIP archives and then move them to a specified folder.
- **Scheduled Automation:**
    - Configure the application to run the organization process automatically at predefined intervals (e.g., every 15, 30, or 60 minutes).
- **Reporting:**
    - Generate detailed reports of all organization activities.
    - Reports can be saved in both `TXT` and `PDF` formats.
    - Reports include information such as the filename, sender, subject, and the action taken.
- **Unsubscribe Assistant:**
    - Scans emails for "List-Unsubscribe" headers and links in the email body.
    - Presents a list of potential subscriptions, allowing users to easily unsubscribe from mailing lists.

### 2.2. User Interface (UI)

The application features a modern and intuitive graphical user interface (GUI) built with the PySide6 framework. The main window is divided into several sections:

- **Accounts:** Manage your email accounts.
- **Rules:** Create, edit, and delete organization rules.
- **Organizer:** Manually trigger the organization process and view real-time progress.
- **Scheduler:** Configure the automated organization schedule.
- **Unsubscriber:** Access the unsubscribe assistant.
- **Settings:** Configure application-wide settings.

## 3. Implementation Details

### 3.1. Architecture

The program follows a modular architecture, with a clear separation between the user interface and the core logic.

- **`main.py`:** The main entry point of the application. It initializes the QApplication and the main window.
- **`ui/`:** Contains the UI files (`.ui`) designed with Qt Designer, and the Python code (`gui.py`, `wizard.py`) that implements the UI logic.
- **`core/`:** Contains the backend logic of the application:
    - **`email_handler.py`:** Manages the connection to the email server, fetching emails, and downloading attachments.
    - **`organizer.py`:** Implements the logic for organizing the downloaded attachments based on the defined rules.
    - **`scheduler.py`:** Handles the scheduling of the organization process.
    - **`report_generator.py`:** Generates the TXT and PDF reports.
    - **`utils.py`:** Provides utility functions, such as logging.

### 3.2. Technical Specifications

- **Programming Language:** Python 3
- **UI Framework:** PySide6
- **Email Protocol:** IMAP
- **Dependencies:** See the `requirements.txt` file for a full list of dependencies.

### 3.3. Key Libraries Used

- **`imaplib`:** For connecting to IMAP servers and fetching emails.
- **`email`:** For parsing email messages and attachments.
- **`keyring`:** For securely storing user credentials in the operating system's credential manager.
- **`reportlab`:** For creating PDF documents.
- **`arabic-reshaper` & `python-bidi`:** To ensure correct display of Arabic text in reports.
- **`BeautifulSoup4`:** For parsing HTML to find unsubscribe links.

## 4. User Guidelines

### 4.1. First-Time Setup

On the first launch, a setup wizard will guide you through the process of adding your first email account. You will need to provide:

- Your email address.
- Your email password (or an app-specific password if you have 2FA enabled).
- The IMAP server address and port for your email provider.

### 4.2. Creating Rules

1.  Navigate to the **Rules** tab.
2.  Click **Add Rule**.
3.  Give your rule a name.
4.  Define the conditions for the rule (e.g., `From` `contains` `"@example.com"`).
5.  Choose the action to perform (e.g., `Move` to `C:\Users\YourUser\Documents\Invoices`).
6.  Save the rule.

### 4.3. Running the Organizer

- **Manual:** Go to the **Organizer** tab and click the **Start** button.
- **Automatic:** Go to the **Scheduler** tab, enable the scheduler, and set your desired interval.

## 5. Conclusion

CortexFile is a comprehensive solution for automating the management of email attachments. By leveraging a powerful rule engine and a user-friendly interface, it helps users save time and keep their files organized. The detailed reporting and logging features provide full transparency into the application's activities.
