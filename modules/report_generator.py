import os
import json


def generate_report(data, output_folder):
    os.makedirs(output_folder, exist_ok=True)

    # ✅ FULL correlation dump
    with open(os.path.join(output_folder, "correlation_output.json"), "w") as f:
        json.dump(data, f, indent=4)

    # Summary report
    report = {
        "total_indicators": len(data),
        "high_severity": [d for d in data if d["severity"] == "HIGH"],
        "medium_severity": [d for d in data if d["severity"] == "MEDIUM"],
        "low_severity": [d for d in data if d["severity"] == "LOW"]
    }

    with open(os.path.join(output_folder, "report.json"), "w") as f:
        json.dump(report, f, indent=4)

    # Text report
    with open(os.path.join(output_folder, "report.txt"), "w") as f:
        f.write("Threat Intelligence Report\n")
        f.write("=========================\n\n")

        f.write(f"Total Unique Indicators: {len(data)}\n\n")

        f.write("HIGH Severity Indicators:\n")
        for item in report["high_severity"]:
            f.write(f"{item['indicator']} (Count: {item['count']})\n")

        f.write("\nMEDIUM Severity Indicators:\n")
        for item in report["medium_severity"]:
            f.write(f"{item['indicator']} (Count: {item['count']})\n")

        f.write("\nLOW Severity Indicators:\n")
        for item in report["low_severity"]:
            f.write(f"{item['indicator']} (Count: {item['count']})\n")