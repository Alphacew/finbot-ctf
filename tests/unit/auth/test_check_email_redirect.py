from urllib.parse import parse_qsl, urlparse

import pytest


@pytest.mark.parametrize(
    "user_email",
    [
        "alice@example.org",
        "dev+test@example.org",
        "x&y@example.org",
        "tag#1@example.org",
        "encoded%2buser@example.org",
    ],
)
def test_magic_link_redirect_keeps_email_intact(client, user_email):
    """Verify finbot/apps/finbot/auth.py URL-encodes special characters (+, &, #) in magic-link redirect emails."""
    res = client.post(
        "/auth/magic-link",
        data={"email": user_email},
        follow_redirects=False,
    )
    assert res.status_code == 303

    redirect_url = urlparse(res.headers.get("location", ""))
    query_params = dict(parse_qsl(redirect_url.query))
    assert query_params.get("email") == user_email
