from flask_mail import Message
from flask import current_app as adp_public_app
from dynamic_config import DynamicConfig


class EmailServices(object):
    def __init__(self):
        """
        Encapsulates ability to send email using USCC mail server
        """
        self._from_address = adp_public_app.config.get("MAIL_DEFAULT_SENDER")

    def send_email(self, subject: str, to_address: list, email_content: str = None, cc_address: list = None):
        """
        Sends an email.

        :param subject: subject of the email
        :param to_address: list of address to send email to.
        :param email_content: Optional the data to be put in the body of the email. If not provided subject is used.
        :param cc_address: Optional - List of addresses to include in the CC of an email msg.
        :return: True/False
        """
        msg = Message(subject, sender=self._from_address, recipients=to_address, cc=cc_address)
        if email_content is not None:
            msg.body = email_content
        else:
            msg.body = subject

        if adp_public_app.config.get("EMAIL_SERVICE_ENABLED", False):
            try:
                adp_public_app.extensions.get("mail").send(msg)
            except AssertionError as ae:
                adp_public_app.logger.exception(f"Error {ae} occurred sending email message")
                return False
        else:
            if DynamicConfig.get_logging_detail_level() >= 5:
                adp_public_app.logger.info(f"Content that would generate email if service was enabled: \nSubject: {subject}\nMsg: {email_content}")
        return True
