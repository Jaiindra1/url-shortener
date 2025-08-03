# TODO: Implement utility functions here
# Consider functions for:
# - Generating short codes
# - Validating URLs
# - Any other helper functions you need

# app/utils.py

import re
import string
import random

def is_valid_url(url):
    pattern = re.compile(
        r'^(https?|ftp):\/\/'
        r'([a-zA-Z0-9\-\.]+\.[a-zA-Z]{2,})'
        r'(\/[^\s]*)?$'
    )
    return bool(pattern.match(url))

def generate_code(length=6):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))
