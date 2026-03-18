from modules.feed_loader import load_feeds
from modules.parser import parse_iocs
from modules.normalizer import normalize_iocs
from modules.validator import validate_iocs
from modules.correlation_engine import correlate_iocs
from modules.blocklist_generator import generate_blocklists
from modules.report_generator import generate_report


def main():
    print("[+] Loading feeds...")
    raw_data = load_feeds("feeds")

    print("[+] Parsing IOCs...")
    parsed_iocs = parse_iocs(raw_data)

    print("[+] Normalizing IOCs...")
    normalized_iocs = normalize_iocs(parsed_iocs)

    print("[+] Validating IOCs...")
    valid_iocs = validate_iocs(normalized_iocs)

    print("[+] Correlating IOCs...")
    correlated_data = correlate_iocs(valid_iocs)

    print("[+] Generating blocklists...")
    generate_blocklists(correlated_data, "output")

    print("[+] Generating report...")
    generate_report(correlated_data, "output")

    print("[✔] Done!")


if __name__ == "__main__":
    main()