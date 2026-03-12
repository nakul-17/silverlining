import subprocess
import os
import glob
import frappe
from frappe.core.doctype.communication.email import make

def fetch_backup_details():
    # Fetch backup details from the Remote Backup doctype
    try:
        source_backup = frappe.db.get_single_value('Remote Backup', 'source_path')
        remote_backup = frappe.db.get_single_value('Remote Backup', 'remote_path')
        return source_backup, remote_backup
    except Exception as e:
        print(f"Error fetching backup details: {e}")
        return None, None

def take_backup():
    try:
        # Run the bench backup command
        subprocess.run(['bench', '--site', "live.cas.com.np", 'backup'], check=True)
        print("Backup completed successfully.")
    except subprocess.CalledProcessError as e:
        print(f"Error during backup: {e}")
        send_failure_email("live.cas.com.np", str(e))
        return None

    # Identify the latest backup file
    backup_dir = f'./sites/live.cas.com.np/private/backups/'
    list_of_files = glob.glob(os.path.join(backup_dir, '*.[st][qti][lz]*'))
    if not list_of_files:
        print("No backup files found.")
        send_failure_email(site_name, "No backup files found.")
        return None
    
    latest_backup_file = max(list_of_files, key=os.path.getctime)
    return latest_backup_file

def send_backup_to_remote(source_backup, remote_backup):
    try:
        
        # Use rclone to transfer the file
        subprocess.run(['rclone', 'copy', source_backup, remote_backup], check=True)
        print("Backup transferred to remote server successfully.")
    except subprocess.CalledProcessError as e:
        print(f"Error during file transfer: {e}")
        send_failure_email(site_name, str(e))

def send_failure_email(site_name, error_message):
    recipient = "admin@example.com"
    subject = f"Backup Failure for Site {site_name}"
    message = f"The backup process for site {site_name} has failed.\n\nError Message:\n{error_message}"
    
    try:
        # Create the email
        make(subject=subject, content=message, recipients=recipient).send()
        print("Failure notification email sent.")
    except Exception as e:
        print(f"Error sending email: {e}")

if __name__ == "__main__":
    frappe.init(site="your-site-name")
   

    site_name, remote_location = fetch_backup_details()

    if site_name and remote_location:
        backup_file = take_backup(site_name)
        if backup_file:
            send_backup_to_remote(backup_file, remote_location)

   
