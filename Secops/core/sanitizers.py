import re

def mask_ip(ip_str: str) -> str:
    """Masks the final octet of an IPv4 address (e.g., 192.168.1.105 -> 192.168.1.***)."""
    parts = ip_str.strip().split(".")
    print(type(parts))
    if len(parts) == 4:
        return f"{'.'.join(parts[:3])}.***"
    return "***.***.***.***"

def strip_tags(msg_str: str) -> str:
    """Removes HTML/XML-style tags from a log message."""
    return re.sub(r"<[^>]+>", "", msg_str).strip()



ip_addr = mask_ip("192.168.1.10")
print(ip_addr)