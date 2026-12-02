import requests
import os


def DownloadImage(image_url, image_path):
    response = requests.get(image_url, timeout=30)
    response.raise_for_status()

    os.makedirs(os.path.dirname(image_path), exist_ok=True)

    with open(image_path, "wb") as file:
        file.write(response.content)

    return image_path
