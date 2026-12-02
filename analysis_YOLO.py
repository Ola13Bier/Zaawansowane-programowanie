
from ultralytics import YOLO

model = YOLO("yolo26n.pt")


def Analysis_photo(image):
    results = model.predict(
        source=image,
        classes=[0],
        save=True
    )
    return results
