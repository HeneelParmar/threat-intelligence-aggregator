import ipaddress
import re

HASH_REGEX = r'^[a-fA-F0-9]{32,64}$'


def validate_iocs(iocs):
    valid = []

    for item in iocs:
        indicator = item["indicator"]

        try:
            ipaddress.ip_address(indicator)
            valid.append(item)
            continue
        except:
            pass

        if indicator.startswith("http"):
            valid.append(item)
        elif re.match(HASH_REGEX, indicator):
            valid.append(item)
        elif "." in indicator:
            valid.append(item)

    return valid