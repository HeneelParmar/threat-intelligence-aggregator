import os


def load_feeds(feed_folder):
    data = []

    for file in os.listdir(feed_folder):
        path = os.path.join(feed_folder, file)

        if os.path.isfile(path):
            with open(path, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read().splitlines()
                data.append({
                    "source": file,
                    "data": content
                })

    return data