
import pika
import json


def send_task(task_id, image_url, output_folder):

    connection = pika.BlockingConnection(
        pika.ConnectionParameters(
            host="localhost",
            port=8081,
            credentials=pika.PlainCredentials("guest", "guest")
        )
    )

    channel = connection.channel()

    # Utworzenie kolejki, jeśli jeszcze nie istnieje
    channel.queue_declare(
        queue="image_tasks",
        durable=True
    )

    # Przygotowanie wiadomości
    message = {
        "id": task_id,
        "url": image_url,
        "output_folder": output_folder
    }

    # Wysłanie zadania do RabbitMQ
    channel.basic_publish(
        exchange="",
        routing_key="image_tasks",
        body=json.dumps(message),
        properties=pika.BasicProperties(
            delivery_mode=2,
            content_type="application/json"
        )
    )

    connection.close()

    print(f"Task {task_id} sent to RabbitMQ")


if __name__ == "__main__":
    import sys
    from uuid import uuid4

    if len(sys.argv) < 3:
        print("Użycie: python producer.py URL FOLDER [LICZBA_ZADAŃ]")
        sys.exit(1)

    image_url = sys.argv[1]
    output_folder = sys.argv[2]
    number_of_tasks = int(sys.argv[3]) if len(sys.argv) > 3 else 1

    for i in range(number_of_tasks):
        task_id = str(uuid4())

        send_task(task_id, image_url, output_folder)

        print(f"Wysłano zadanie {i + 1}/{number_of_tasks}: {task_id}")
