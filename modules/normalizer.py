from datetime import datetime


def normalize_iocs(parsed_iocs):
    normalized = []

    for item in parsed_iocs:
        normalized.append({
            "indicator": item["indicator"].lower(),
            "source": item["source"],
            "timestamp": datetime.now().isoformat()
        })

    return normalized