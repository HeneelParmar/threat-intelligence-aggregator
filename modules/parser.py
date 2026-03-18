import re

IP_REGEX = r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b'
URL_REGEX = r'https?://[^\s]+'
DOMAIN_REGEX = r'\b(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}\b'
HASH_REGEX = r'\b[a-fA-F0-9]{32,64}\b'


def parse_iocs(feed_data):
    parsed = []

    for feed in feed_data:
        source = feed["source"]

        for line in feed["data"]:
            iocs = []

            iocs += re.findall(IP_REGEX, line)
            iocs += re.findall(URL_REGEX, line)
            iocs += re.findall(HASH_REGEX, line)
            iocs += re.findall(DOMAIN_REGEX, line)

            for ioc in iocs:
                parsed.append({
                    "indicator": ioc,
                    "source": source
                })

    return parsed