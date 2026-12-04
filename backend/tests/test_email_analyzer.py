
import unittest

from app.services.email_analyzer import analyze_email


class TestEmailAnalyzer(unittest.TestCase):

    def test_critical_phishing_email(self):
        result = analyze_email(
            sender="security-alert@fake-example.com",
            subject="URGENT: Account Suspended",
            body=(
                "Your account has been suspended. "
                "Click here to verify your password immediately."
            ),
            ml_prediction="Spam/Phishing"
        )

        self.assertEqual(result["risk_level"], "Critical")
        self.assertGreaterEqual(result["risk_score"], 75)

    def test_high_risk_phishing_email(self):
        result = analyze_email(
            sender="security@example.com",
            subject="Urgent account verification",
            body=(
                "Please verify your password immediately. "
                "Click here to access your account."
            ),
            ml_prediction="Spam/Phishing"
        )

        self.assertEqual(result["risk_score"], 55)
        self.assertEqual(result["risk_level"], "High")

    def test_legitimate_email(self):
        result = analyze_email(
            sender="john@example.com",
            subject="Meeting Schedule",
            body="Hello, our meeting is scheduled for tomorrow.",
            ml_prediction="Legitimate"
        )

        self.assertEqual(result["risk_score"], 0)
        self.assertEqual(result["risk_level"], "Low")

    def test_risk_factors_are_returned(self):
        result = analyze_email(
            sender="security-alert@example.com",
            subject="Urgent password verification",
            body="Please verify your password immediately.",
            ml_prediction="Spam/Phishing"
        )

        self.assertIsInstance(result["risk_factors"], list)
        self.assertGreater(len(result["risk_factors"]), 0)

    def test_risk_score_never_exceeds_100(self):
        result = analyze_email(
            sender="security-alert-verify@example.com",
            subject="Urgent account suspended",
            body=(
                "Urgent! Verify your account and password. "
                "Click here to claim your reward. "
                "Your bank details are required."
            ),
            ml_prediction="Spam/Phishing"
        )

        self.assertLessEqual(result["risk_score"], 100)
        self.assertGreaterEqual(result["risk_score"], 0)

    def test_suspicious_email(self):
        result = analyze_email(
            sender="support-update@example.com",
            subject="Your account needs verification",
            body="Please verify your account immediately.",
            ml_prediction="Spam/Phishing"
        )

        self.assertGreater(result["risk_score"], 0)
        self.assertGreater(len(result["risk_factors"]), 0)

    # Suspicious URL detection tests

    def test_ip_based_suspicious_url(self):
        result = analyze_email(
            sender="user@example.com",
            subject="Check this link",
            body="Visit http://192.168.1.100/login",
            ml_prediction="Legitimate"
        )

        self.assertEqual(
            result["scoring_details"]["suspicious_urls"], 25
        )

    def test_punycode_suspicious_url(self):
        result = analyze_email(
            sender="user@example.com",
            subject="Check this link",
            body="Visit http://xn--example-9d0b.com/login",
            ml_prediction="Legitimate"
        )

        self.assertEqual(
            result["scoring_details"]["suspicious_urls"], 25
        )

    def test_multiple_hyphens_suspicious_url(self):
        result = analyze_email(
            sender="user@example.com",
            subject="Check this link",
            body="Visit http://secure-account-login-update.com",
            ml_prediction="Legitimate"
        )

        self.assertEqual(
            result["scoring_details"]["suspicious_urls"], 25
        )


if __name__ == "__main__":
    unittest.main()
