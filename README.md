# CortexFile - Email Attachment Organizer

## Overview

CortexFile is a desktop application designed to automate the organization of your email attachments. It connects to your email account, scans for attachments based on rules you define, and then downloads and organizes them into folders on your computer.

## Features

- **Multiple Email Accounts:** Connect to and manage multiple email accounts (supports IMAP).
- **Customizable Rules:** Create powerful rules to filter emails by sender, subject, and date.
- **Flexible Actions:** Move, copy, rename, or extract attachments based on your rules.
- **Scheduled Automation:** Set the application to run automatically at regular intervals.
- **Detailed Reports:** Generate reports in TXT or PDF format to track all organization tasks.
- **Unsubscribe Helper:** Finds and lists unsubscribe links from your emails to help you clean up your inbox.
- **User-Friendly Interface:** An intuitive graphical user interface built with PySide6.

## Dependencies

The application requires the following Python libraries:

- `PySide6`: For the graphical user interface.
- `keyring`: For securely storing email account passwords.
- `reportlab`: For generating PDF reports.
- `arabic-reshaper`: For correct rendering of Arabic text in reports.
- `python-bidi`: For bidirectional text support (for Arabic) in reports.
- `beautifulsoup4`: For parsing HTML content from emails.
- `pyqtgraph`: For plotting and data visualization.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/adem778/EmailAttachmentOrganizer-CortexFile.git
    cd EmailAttachmentOrganizer-CortexFiler
    ```
2.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## Usage

1.  **Run the application:**
    ```bash
    python main.py
    ```
2.  **Setup Wizard:** On the first run, a setup wizard will guide you through adding your email account(s).
3.  **Create Rules:** Use the "Rules" section to define how you want your attachments to be organized.
4.  **Run Organizer:** Manually trigger the organization process or set a schedule for automatic runs.
5.  **View Reports:** Check the `logs` directory for detailed reports of the organization tasks.

## Support

For any issues or questions, please open an issue on the GitHub repository.
