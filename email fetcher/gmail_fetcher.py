import imaplib
import email

# Your credentials
user = "your email"
password = "app password"

imap_url = "imap.gmail.com"

# Connect securely
con = imaplib.IMAP4_SSL(imap_url)

# Login
con.login(user, password)
print("Login successful!")

# Select inbox
con.select("INBOX")

# Search emails from a sender
result, data = con.search(None, 'FROM', '"example@gmail.com"')

mail_ids = data[0].split()

# Fetch latest emails
for mail_id in reversed(mail_ids):

    result, msg_data = con.fetch(mail_id, "(RFC822)")

    for response_part in msg_data:
        if isinstance(response_part, tuple):

            msg = email.message_from_bytes(response_part[1])

            print("Subject:", msg["subject"])
            print("From:", msg["from"])

            # Get body
            if msg.is_multipart():
                for part in msg.walk():
                    if part.get_content_type() == "text/plain":
                        body = part.get_payload(decode=True).decode()
                        print(body)
            else:
                body = msg.get_payload(decode=True).decode()
                print(body)

            print("=" * 50)