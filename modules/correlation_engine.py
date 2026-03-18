from collections import defaultdict


def correlate_iocs(iocs):
    freq = defaultdict(lambda: {"count": 0, "sources": set()})

    for item in iocs:
        ind = item["indicator"]
        freq[ind]["count"] += 1
        freq[ind]["sources"].add(item["source"])

    result = []

    for ind, data in freq.items():
        count = data["count"]

        if count >= 3:
            severity = "HIGH"
        elif count == 2:
            severity = "MEDIUM"
        else:
            severity = "LOW"

        result.append({
            "indicator": ind,
            "count": count,
            "sources": list(data["sources"]),
            "severity": severity
        })

    return result