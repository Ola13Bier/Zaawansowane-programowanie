
import os

from sqlalchemy import create_engine, Column, String, Integer
from sqlalchemy.orm import declarative_base, sessionmaker


# =====================================
# KONFIGURACJA BAZY DANYCH
# =====================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "results.db")

DATABASE_URL = f"sqlite:///{DB_PATH}"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
    echo=False
)

SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False
)

Base = declarative_base()


# =====================================
# MODEL TABELI
# =====================================

class Result(Base):
    __tablename__ = "wyniki"

    id = Column(String, primary_key=True, index=True)
    nazwa = Column(String, nullable=False)
    liczba_osob = Column(Integer, nullable=False)
    folder = Column(String, nullable=False)


# =====================================
# TWORZENIE TABELI
# =====================================

def init_db():
    try:
        Base.metadata.create_all(bind=engine)
        print("Baza danych została zainicjalizowana.")
        print("Ścieżka:", DB_PATH)

    except Exception as error:
        print("Błąd inicjalizacji bazy:", repr(error))
        raise


# =====================================
# ZAPIS WYNIKU
# =====================================

def save_result(task_id, name, number_of_people, folder):
    db = SessionLocal()

    try:
        print("\n========== ZAPIS DO BAZY ==========")
        print("ID:", task_id)
        print("Nazwa:", name)
        print("Liczba osób:", number_of_people)
        print("Folder:", folder)

        result = db.query(Result).filter(
            Result.id == task_id
        ).first()

        if result is None:
            result = Result(id=task_id)

        result.nazwa = name
        result.liczba_osob = number_of_people
        result.folder = folder

        db.add(result)

        db.commit()
        db.refresh(result)

        print("ZAPIS ZAKOŃCZONY POMYŚLNIE")
        print("Zapisany ID:", result.id)
        print("===================================\n")

        return result

    except Exception as error:
        db.rollback()
        print("BŁĄD ZAPISU SQLITE:", repr(error))
        raise

    finally:
        db.close()


# =====================================
# ODCZYT JEDNEGO WYNIKU
# =====================================

def get_result(task_id):
    db = SessionLocal()

    try:
        result = db.query(Result).filter(
            Result.id == task_id
        ).first()

        if result is None:
            print("Nie znaleziono zadania:", task_id)
            return None

        return {
            "id": result.id,
            "nazwa": result.nazwa,
            "liczba_osob": result.liczba_osob,
            "folder": result.folder
        }

    except Exception as error:
        print("BŁĄD ODCZYTU:", repr(error))
        raise

    finally:
        db.close()


# =====================================
# ODCZYT WSZYSTKICH WYNIKÓW
# =====================================

def get_all_results():
    db = SessionLocal()

    try:
        results = db.query(Result).all()

        return [
            {
                "id": result.id,
                "nazwa": result.nazwa,
                "liczba_osob": result.liczba_osob,
                "folder": result.folder
            }
            for result in results
        ]

    except Exception as error:
        print("BŁĄD ODCZYTU REKORDÓW:", repr(error))
        raise

    finally:
        db.close()


# =====================================
# INICJALIZACJA
# =====================================

init_db()
