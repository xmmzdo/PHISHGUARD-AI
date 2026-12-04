from email import policy
from email.parser import BytesParser


def parse_email_file(file_content: bytes):
    """
    Parse an EML file and extract important email details.
    """

    # Remove UTF-8 BOM if present
    if file_content.startswith(b"\xef\xbb\xbf"):
        file_content = file_content[3:]

    message = BytesParser(
        policy=policy.default
    ).parsebytes(file_content)

    sender = message.get("From", "")
    receiver = message.get("To", "")
    subject = message.get("Subject", "")
    date = message.get("Date", "")

    body = ""

    if message.is_multipart():

        for part in message.walk():

            if part.get_content_type() == "text/plain":

                if part.get_content_disposition() == "attachment":
                    continue

                payload = part.get_content()

                if isinstance(payload, str):
                    body += payload + "\n"

    else:

        if message.get_content_type() == "text/plain":

            payload = message.get_content()

            if isinstance(payload, str):
                body = payload

    return {
        "sender": sender,
        "receiver": receiver,
        "subject": subject,
        "date": date,
        "body": body.strip()
    }