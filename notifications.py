import smtplib
from email.message import EmailMessage
from urllib.parse import urlsplit

import requests


def send_email(config, recipient, listing):
    message = EmailMessage()
    message["From"] = config["sender"]
    message["To"] = recipient
    message["Subject"] = "Internship Tracker reminder"
    message.set_content(f"Review your saved application for {listing['role']} at {listing['company']}.")
    with smtplib.SMTP_SSL(config["host"], int(config.get("port", 465)), timeout=12) as client:
        client.login(config["username"], config["password"])
        client.send_message(message)


def send_discord(webhook, listing):
    url = urlsplit(webhook)
    if url.scheme != "https" or url.hostname != "discord.com" or not url.path.startswith("/api/webhooks/"):
        raise ValueError("Invalid Discord webhook")
    response = requests.post(webhook, params={"wait": "true"}, json={
        "content": f"Internship to review: {listing['role']} at {listing['company']}",
        "allowed_mentions": {"parse": []},
    }, timeout=12, allow_redirects=False)
    if response.status_code != 200:
        raise RuntimeError("Discord delivery failed")


def send_slack(webhook, listing):
    url = urlsplit(webhook)
    if url.scheme != "https" or url.hostname != "hooks.slack.com" or not url.path.startswith("/services/"):
        raise ValueError("Invalid Slack webhook")
    text = f"Internship to review: {listing['role']} at {listing['company']}"
    response = requests.post(webhook, json={"text": text, "mrkdwn": False},
                             timeout=12, allow_redirects=False)
    if response.status_code != 200 or response.text.strip() != "ok":
        raise RuntimeError("Slack delivery failed")
