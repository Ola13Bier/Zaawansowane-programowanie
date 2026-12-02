from database import get_all_results, DB_PATH


def check_database():
    print("=" * 50)
    print("SPRAWDZANIE BAZY DANYCH")
    print("=" * 50)

    print(f"\nŚcieżka bazy: {DB_PATH}")

    try:
        results = get_all_results()

        print(f"\nLiczba rekordów: {len(results)}")

        if not results:
            print("\nBAZA DANYCH JEST PUSTA.")
            return

        print("\nZAPISANE WYNIKI:")
        print("-" * 50)

        for index, result in enumerate(results, start=1):
            print(f"\nRekord {index}")
            print(f"ID zadania:       {result['id']}")
            print(f"Nazwa zdjęcia:    {result['nazwa']}")
            print(f"Liczba osób:      {result['liczba_osob']}")
            print(f"Folder:           {result['folder']}")
            print("-" * 50)

    except Exception as error:
        print("\nWYSTĄPIŁ BŁĄD PODCZAS ODCZYTU BAZY:")
        print(error)


if __name__ == "__main__":
    check_database()
