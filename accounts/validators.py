import re
from django.core.exceptions import ValidationError

class CustomPasswordValidator:

    def validate(self, password, user=None):

        if len(password) < 8:
            raise ValidationError("Password must be at least 8 characters long.")

        if not password.isalnum():
            raise ValidationError("Password must contain only letters and numbers (no special characters).")

        if not re.search(r'[A-Z]', password):
            raise ValidationError("Password must contain at least 1 uppercase letter.")

        if len(re.findall(r'[a-z]', password)) < 2:
            raise ValidationError("Password must contain at least 2 lowercase letters.")

    def get_help_text(self):
        return "Password must be at least 8 characters, alphanumeric, with 1 uppercase and 2 lowercase letters."