"""Check that Mini App data really comes from Telegram (TZ §6, PRD F16).

Telegram.WebApp.initData is a query string signed with our bot token. initDataUnsafe in the browser
is NOT checked by anyone, so the server must check the signature itself before it trusts the user id.
Algorithm (core.telegram.org/bots/webapps, "Validating data received via the Mini App", read 2026-12-16):

    data_check_string = all fields except hash, sorted by key, "key=value" joined by "\n"
    secret_key        = HMAC_SHA256(key="WebAppData", message=bot_token)
    valid             = hex(HMAC_SHA256(key=secret_key, message=data_check_string)) == hash
"""
import hashlib
import hmac
import json
import re
import time
from urllib.parse import parse_qsl

MAX_AGE = 60 * 60        # initData is a bearer token: refuse it an hour after the Mini App opened
HASH_FORMAT = re.compile(r"[0-9a-f]{64}")
CLOCK_SKEW = 60          # allow the phone's clock to be a minute ahead


class InvalidInitData(ValueError):
    """The data was not signed by Telegram for our bot, is too old or is malformed."""


def validate_init_data(init_data: str, bot_token: str, now: float | None = None, max_age: int = MAX_AGE) -> dict:
    """Return the fields of a valid initData (user parsed from JSON), or raise InvalidInitData."""
    if not bot_token:
        raise InvalidInitData("bot token is not configured")
    if not init_data or len(init_data) > 4096:
        raise InvalidInitData("empty or too long")
    try:
        pairs = parse_qsl(init_data, keep_blank_values=True, strict_parsing=True)
    except ValueError:
        raise InvalidInitData("not a query string") from None
    fields = dict(pairs)
    if len(fields) != len(pairs):
        raise InvalidInitData("a field is repeated")  # two "user" fields could smuggle a second value

    received_hash = fields.pop("hash", "")
    if not HASH_FORMAT.fullmatch(received_hash):  # also keeps non-ASCII out of compare_digest (TypeError)
        raise InvalidInitData("bad hash format")
    data_check_string = "\n".join(f"{key}={value}" for key, value in sorted(fields.items()))
    secret_key = hmac.new(b"WebAppData", bot_token.encode(), hashlib.sha256).digest()
    expected = hmac.new(secret_key, data_check_string.encode(), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, received_hash):  # constant time: no hints from timing
        raise InvalidInitData("bad signature")

    try:
        auth_date = int(fields.get("auth_date", ""))
    except ValueError:
        raise InvalidInitData("no auth_date") from None
    now = time.time() if now is None else now
    if auth_date > now + CLOCK_SKEW or now - auth_date > max_age:
        raise InvalidInitData("outdated")

    if "user" in fields:
        try:
            fields["user"] = json.loads(fields["user"])
        except ValueError:
            raise InvalidInitData("user is not JSON") from None
    if not isinstance(fields.get("user"), dict) or not isinstance(fields["user"].get("id"), int):
        raise InvalidInitData("no user id")
    return fields
