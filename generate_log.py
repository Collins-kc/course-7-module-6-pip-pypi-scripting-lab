from datetime import datetime

API_URL = "https://jsonplaceholder.typicode.com/posts/1"


def fetch_data():
    """Fetch one post from the public API. Return {} if it fails."""
    # Imported here so generate_log() works even without requests installed
    import requests

    try:
        response = requests.get(API_URL, timeout=10)
    except requests.RequestException:
        return {}
    if response.status_code == 200:
        return response.json()
    return {}


def generate_log(data):
    """Write each entry to a dated log file and return the filename."""
    if not isinstance(data, list):
        raise ValueError("data must be a list")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    with open(filename, "w") as file:
        for entry in data:
            file.write(f"{entry}\n")

    print(f"Log written to {filename}")
    return filename


if __name__ == "__main__":
    post = fetch_data()
    title = post.get("title", "No title found")
    print("Fetched Post Title:", title)

    log_data = ["User logged in", "User updated profile", "Report exported"]
    log_data.append(f"Fetched post title: {title}")
    generate_log(log_data)
