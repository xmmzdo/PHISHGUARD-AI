import re
from urllib.parse import urlparse
from email.utils import parseaddr


def extract_urls(text: str):
    """
    Extract HTTP and HTTPS URLs from email content.
    """

    if not isinstance(text, str):
        return []

    url_pattern = r"https?://[^\s<>\"']+"

    urls = re.findall(url_pattern, text, flags=re.IGNORECASE)

    cleaned_urls = [
        url.rstrip(".,;:!?)]}")
        for url in urls
    ]

    return list(dict.fromkeys(cleaned_urls))


def extract_domains(urls: list):
    """
    Extract domain names from URLs.
    """

    domains = []

    for url in urls:
        try:
            parsed_url = urlparse(url)
            domain = parsed_url.hostname

            if domain:
                domains.append(domain.lower())

        except ValueError:
            continue

    return list(dict.fromkeys(domains))

    from email.utils import parseaddr


def extract_sender_info(sender: str):
    """
    Extract sender email address, username and domain.
    """

    if not isinstance(sender, str):
        return {
            "email": "",
            "username": "",
            "domain": ""
        }

    _, email_address = parseaddr(sender)

    if "@" not in email_address:
        return {
            "email": "",
            "username": "",
            "domain": ""
        }

    username, domain = email_address.rsplit("@", 1)

    return {
        "email": email_address.lower(),
        "username": username,
        "domain": domain.lower()
    }