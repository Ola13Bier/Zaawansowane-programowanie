
import pika
import json
import os

from database import save_result
from urllib.parse import urlparse, unquote
from downloadImage import DownloadImage
from peopleCounter import CountPeople
from analysis_YOLO import Analysis_photo


def process_image(task):

    task_id = task["id"]
    image_url = task["url"]
    output_folder = task.get("output_folder", "results")

    os.makedirs(output_folder, exist_ok=True)

    # 1. Pobranie nazwy zdjęcia
    image_name = os.path.basename(
        unquote(urlparse(image_url).path)
    )

    if not image_name:
        image_name = f"{task_id}.jpg"

    # 2. Pobranie zdjęcia
    image_path = os.path.join(output_folder, f"{task_id}.jpg")

    try:
        DownloadImage(image_url, image_path)

        # Analiza YOLO
        yolo_results = Analysis_photo(image_path)

        # Zliczenie osób
        number_of_people = CountPeople(image_path)

        # 5. Zapis wyniku w bazie danych
        save_result(
            task_id,
            image_name,
            number_of_people,
            output_folder
        )

        print(f"Wykryto {number_of_people} osób")
        print(f"Wynik zapisano w bazie danych: {task_id}")

    finally:
        # Usunięcie zdjęcia tymczasowego
        if os.path.exists(image_path):
            os.remove(image_path)


def callback(ch, method, properties, body):

    task = json.loads(body)

    try:
        process_image(task)
        ch.basic_ack(delivery_tag=method.delivery_tag)

    except Exception as error:

        print(f"Błąd: {error}")

        ch.basic_nack(
            delivery_tag=method.delivery_tag,
            requeue=False
        )


connection = pika.BlockingConnection(
    pika.ConnectionParameters(
        host="localhost",
        port=8081,
        credentials=pika.PlainCredentials("guest", "guest")
    )
)

channel = connection.channel()

channel.queue_declare(
    queue="image_tasks",
    durable=True
)

channel.basic_qos(prefetch_count=1)

channel.basic_consume(
    queue="image_tasks",
    on_message_callback=callback
)

print("Consumer uruchomiony")

channel.start_consuming()
