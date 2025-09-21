# User Guide: CortexFile - Email Attachment Organizer

## 1. Installation

To use CortexFile, you need to have Python installed on your computer. If you don't have Python, you can download it from [python.org](https://python.org).

1.  **Download the Project:**
    -   You can download the project as a ZIP file from the GitHub repository and extract it to a folder on your computer.

2.  **Install Dependencies:**
    -   Open a terminal or command prompt.
    -   Navigate to the project directory (the folder where you extracted the project).
    -   Run the following command to install the required libraries:
        ```bash
        pip install -r requirements.txt
        ```

## 2. Initial Setup

When you run the application for the first time, a setup wizard will appear to help you configure your email account.

1.  **Run the Application:**
    -   Open a terminal or command prompt.
    -   Navigate to the project directory.
    -   Run the following command:
        ```bash
        python main.py
        ```

2.  **Setup Wizard:**
    -   **Email Provider:** Select your email provider from the dropdown list (e.g., Gmail, Outlook). If your provider is not listed, select "Other" and manually enter the IMAP server details.
    -   **Email Address:** Enter your full email address.
    -   **Password:** Enter your email password. **Note:** If you have two-factor authentication (2FA) enabled, you will need to generate an "app password" from your email provider's security settings and use that here.
    -   **Click "Finish"** to save the configuration.

## 3. Operating the Application

### 3.1. Adding Rules

Rules tell CortexFile how to organize your attachments.

1.  Go to the **Rules** tab.
2.  Click **Add Rule**.
3.  **Rule Name:** Give your rule a descriptive name (e.g., "Invoices from ACME Corp").
4.  **Conditions:** Define the conditions that an email must meet for this rule to apply.
    -   You can add multiple conditions.
    -   **Logic:** Choose whether **All (AND)** conditions must be met or if **Any (OR)** condition is sufficient.
    -   **Field:** Choose whether to filter by `sender` or `subject`.
    -   **Operator:** Choose how to compare the field (e.g., `contains`, `equals`).
    -   **Value:** Enter the text to search for (e.g., `"@acme.com"`, `"Invoice"`).
5.  **Action:** Choose what to do with the attachments of matching emails.
    -   **Type:** `Move`, `Copy`, `Rename`, or `Extract`.
    -   **Destination:** Select the folder where the attachments should be saved.
6.  Click **Save**.

### 3.2. Running the Organizer

You can run the organizer manually or set it to run automatically.

-   **Manual Run:**
    1.  Go to the **Organizer** tab.
    2.  Select the folders you want to scan.
    3.  Click **Start**.
    4.  The progress will be displayed in the log view.

-   **Automatic Run (Scheduler):**
    1.  Go to the **Scheduler** tab.
    2.  Check the **Enable Scheduler** box.
    3.  Select the desired interval (e.g., 30 minutes).
    4.  The organizer will now run automatically in the background.

### 3.3. Unsubscribe Assistant

This feature helps you find and unsubscribe from mailing lists.

1.  Go to the **Unsubscriber** tab.
2.  Click **Scan for Subscriptions**.
3.  The application will scan your emails and list any potential subscriptions it finds.
4.  Click the link in the **Link** column to open the unsubscribe page in your web browser.

## 4. Troubleshooting and Best Practices

-   **App Password for 2FA:** If you are having trouble logging in, make sure you are using an app password if you have 2FA enabled on your email account.
-   **Check Logs:** If something is not working as expected, check the `errors.log` file in the `logs` directory for any error messages.
-   **Firewall:** Ensure that your firewall is not blocking the application from accessing the internet.
-   **Start Small:** When creating new rules, it's a good practice to test them with a manual run on a specific folder before enabling the scheduler.
-   **Backup:** While the application is designed to be safe, it is always a good practice to have a backup of your important files.
