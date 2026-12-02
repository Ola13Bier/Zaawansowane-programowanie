
from fastapi import FastAPI
from database import get_all_results, get_result, DB_PATH

app = FastAPI()


@app.get("/")
def home():
    return {"message": "API YOLO działa"}


# Wyświetlenie wszystkich danych zapisanych w bazie
@app.get("/results")
def get_all_task_results():
    results = get_all_results()

    return {
        "baza_danych": DB_PATH,
        "count": len(results),
        "results": results
    }


# Wyświetlenie konkretnego rekordu po ID
@app.get("/result/{task_id}")
def get_task_result(task_id: str):
    result = get_result(task_id)

    if result is None:
        return {
            "id": task_id,
            "status": "NOT_FOUND"
        }

    return {
        "id": result["id"],
        "status": "COMPLETED",
        "nazwa": result["nazwa"],
        "liczba_osob": result["liczba_osob"],
        "folder": result["folder"]
    }
