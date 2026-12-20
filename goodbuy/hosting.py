"""Host-dependent settings, kept as small functions so they can be tested."""


def allowed_hosts(environ) -> list[str]:
    """DJANGO_ALLOWED_HOSTS plus the onrender.com host name Render sets itself."""
    hosts = [h.strip() for h in environ.get("DJANGO_ALLOWED_HOSTS", "localhost,127.0.0.1").split(",") if h.strip()]
    render_host = environ.get("RENDER_EXTERNAL_HOSTNAME", "").strip()
    if render_host and render_host not in hosts:
        hosts.append(render_host)
    return hosts


def site_url(environ) -> str:
    """Public address of the site: SITE_URL, else Render's RENDER_EXTERNAL_URL, else local."""
    url = environ.get("SITE_URL", "").strip() or environ.get("RENDER_EXTERNAL_URL", "").strip()
    return (url or "http://localhost:8000").rstrip("/")


def unquoted(value):
    """'"abc"' -> 'abc': quotes pasted around a value in a hosting form are not part of it."""
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1].strip()
    return value
