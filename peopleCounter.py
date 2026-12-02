from analysis_YOLO import model
import cv2


def CountPeople(pathFile):
    image = cv2.imread(pathFile)

    if image is None:
        raise ValueError("Nie udało się wczytać zdjęcia")

    people = 0
    results = model.predict(pathFile)

    for result in results:
        for box in result.boxes:
            if int(box.cls[0]) == 0:
                people = people + 1
    return people
