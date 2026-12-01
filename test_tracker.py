import unittest
from unittest.mock import patch

from notifications import send_discord, send_email

ROLE = {"role": "Analyst", "company": "Bank of Montreal"}


class NotificationTests(unittest.TestCase):
    @patch("notifications.smtplib.SMTP_SSL")
    def test_mail(self, smtp):
        send_email(dict(host="smtp.example.org", username="user", password="test",
                        sender="pilot@example.org"), "tester@example.org", ROLE)
        msg = smtp.return_value.__enter__.return_value.send_message.call_args.args[0]
        self.assertEqual(msg["To"], "tester@example.org")
        self.assertIn("Analyst at Bank of Montreal", msg.get_content())

    @patch("notifications.requests.post")
    def test_discord(self, post):
        url = "https://discord.com/api/webhooks/123/example"
        post.return_value.status_code = 200
        send_discord(url, ROLE)
        payload = post.call_args.kwargs["json"]
        self.assertEqual(payload["allowed_mentions"], {"parse": []})
        self.assertIn("Bank of Montreal", payload["content"])
        post.return_value.status_code = 429
        with self.assertRaises(RuntimeError):
            send_discord(url, ROLE)


class TrackerTests(unittest.TestCase):
    @patch("storage.Store.list_saved")
    @patch("storage.Store.save")
    @patch("urllib.request.urlopen", side_effect=OSError("offline fixture"))
    def test_bmo(self, unused_fetch, save, saved):
        from streamlit.testing.v1 import AppTest
        app = AppTest.from_file("app.py", default_timeout=20)
        app.secrets.update({"SUPABASE_URL": "https://example.org", "SUPABASE_ANON_KEY": "test"})
        app.session_state["auth"] = {"access_token": "test", "user": {"id": "pilot", "email": "test@example.org"}}
        saved.return_value = []
        app.run()
        app.text_input[0].set_value("Bank of Montreal").run()
        listing = "af48909006f4673e"
        app.button(key=listing).click().run()
        next(b for b in app.button if b.label == "Save internship").click().run()
        save.assert_called_with("test", "pilot", listing, "Interested", "")
        saved.return_value = [{"listing_id": listing, "status": "Interested", "next_step": ""}]
        app.radio[0].set_value("My applications").run()
        app.selectbox[0].set_value("Applied")
        app.text_input[0].set_value("Follow up Friday")
        next(b for b in app.button if b.label == "Save changes").click().run()
        save.assert_called_with("test", "pilot", listing, "Applied", "Follow up Friday")
        self.assertFalse(app.exception)
