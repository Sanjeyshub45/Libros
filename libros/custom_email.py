import frappe

def get_sender_details():
    print("=" * 50)
    print("get_sender_details() CALLED")
    print("=" * 50)

    return "HR Team", "aerele@example.com"


def send(self, sender, recipient, msg):
    print("=" * 50)
    print("override_email_send() CALLED")
    print("=" * 50)

    print("Sender:", sender)
    print("Recipient:", recipient)
    print("Subject:", msg["Subject"])

    # Don't actually send an email
    self.update_status("Sent")