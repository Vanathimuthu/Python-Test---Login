import base64
import hashlib
import hmac
import json
from django.conf import settings

def tokenforlogin(payload):
    header = {
        'alg': 'HS256',
        'typ': 'JWT',
    }

    def encode(data):
        value = json.dumps(data, separators=(',', ':')).encode()
        return base64.urlsafe_b64encode(value).decode().rstrip('=')

    header_part = encode(header)
    payload_part = encode(payload)
    message = f'{header_part}.{payload_part}'.encode()
    signature = base64.urlsafe_b64encode(
        hmac.new(settings.SECRET_KEY.encode(), message, hashlib.sha256).digest()
    ).decode().rstrip('=')

    return f'{header_part}.{payload_part}.{signature}'

