import os


def generate_blocklists(data, output_folder):
    os.makedirs(output_folder, exist_ok=True)

    ip_file = open(os.path.join(output_folder, "ip_blocklist.txt"), "w")
    url_file = open(os.path.join(output_folder, "url_blocklist.txt"), "w")
    hash_file = open(os.path.join(output_folder, "hash_blocklist.txt"), "w")

    for item in data:
        ind = item["indicator"]

        if ind.startswith("http"):
            url_file.write(ind + "\n")
        elif len(ind) >= 32 and all(c in "0123456789abcdef" for c in ind.lower()):
            hash_file.write(ind + "\n")
        else:
            ip_file.write(ind + "\n")

    ip_file.close()
    url_file.close()
    hash_file.close()