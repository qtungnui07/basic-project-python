import os
import smtplib
from tkinter import Tk, Label, Entry, Text, Button, filedialog, END, messagebox
from email.mime.text import MIMEText
from email.mime.image import MIMEImage
from email.mime.application import MIMEApplication
from email.mime.multipart import MIMEMultipart

EMAIL_USER = ""
EMAIL_PASS = ""  # Gmail App Password

attachments = []
images = []

def choose_files(file_list, file_type):
    files = filedialog.askopenfilenames(title=f"Select {file_type}")
    if files:
        file_list.extend(files)
        messagebox.showinfo("Success", f"Selected {len(files)} {file_type.lower()}(s).")

def send_email():
    recipients = entry_to.get().split(",")
    subject = entry_subject.get()
    text = text_body.get("1.0", END).strip()

    if not recipients or not subject or not text:
        messagebox.showerror("Error", "Please fill in all required fields.")
        return

    try:
        msg = MIMEMultipart()
        msg['From'] = EMAIL_USER
        msg['To'] = ", ".join(recipients)
        msg['Subject'] = subject
        msg.attach(MIMEText(text, "plain"))

        # Attach images
        for img_path in images:
            with open(img_path, 'rb') as f:
                msg.attach(MIMEImage(f.read(), name=os.path.basename(img_path)))

        # Attach other files
        for file_path in attachments:
            with open(file_path, 'rb') as f:
                file = MIMEApplication(f.read(), name=os.path.basename(file_path))
            file['Content-Disposition'] = f'attachment; filename="{os.path.basename(file_path)}"'
            msg.attach(file)

        smtp = smtplib.SMTP("smtp.gmail.com", 587)
        smtp.starttls()
        smtp.login(EMAIL_USER, EMAIL_PASS)
        smtp.sendmail(EMAIL_USER, recipients, msg.as_string())
        smtp.quit()

        messagebox.showinfo("Success", "Email has been sent!")
    except Exception as e:
        messagebox.showerror("Error", str(e))

# GUI
root = Tk()
root.title("Send Email with Python")
root.geometry("500x500")

Label(root, text="Recipients (comma-separated):").pack()
entry_to = Entry(root, width=60)
entry_to.pack()

Label(root, text="Subject:").pack()
entry_subject = Entry(root, width=60)
entry_subject.pack()

Label(root, text="Message:").pack()
text_body = Text(root, height=10, width=60)
text_body.pack()

Button(root, text="Select Images", command=lambda: choose_files(images, "Images")).pack(pady=5)
Button(root, text="Select Attachments", command=lambda: choose_files(attachments, "Files")).pack(pady=5)

Button(root, text="Send Email", command=send_email).pack(pady=10)

root.mainloop()
