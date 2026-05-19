import imaplib
import email

# Your Gmail credentials
user = "your email"
password = "app password"

# Connect to Gmail
con = imaplib.IMAP4_SSL("imap.gmail.com")

# Login
con.login(user, password)

print("Login successful!")

# Open inbox
con.select("INBOX")

# Email address to search
sender_email = "sender email"

# Search emails from sender
status, messages = con.search(None, 'FROM', f'"{sender_email}"')

# Get email IDs
mail_ids = messages[0].split()

print(f"Found {len(mail_ids)} emails from {sender_email}")

# Loop through emails
for mail_id in reversed(mail_ids):

    status, msg_data = con.fetch(mail_id, "(RFC822)")

    for response_part in msg_data:

        if isinstance(response_part, tuple):

            # Convert bytes to email message
            msg = email.message_from_bytes(response_part[1])

            # Print details
            print("\n==============================")
            print("FROM:", msg["from"])
            print("SUBJECT:", msg["subject"])

            # Extract body
            if msg.is_multipart():

                for part in msg.walk():

                    if part.get_content_type() == "text/plain":

                        body = part.get_payload(decode=True)

                        if body:
                            print("BODY:")
                            print(body.decode())

            else:

                body = msg.get_payload(decode=True)

                if body:
                    print("BODY:")
                    print(body.decode())