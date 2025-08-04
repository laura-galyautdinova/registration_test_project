# Test automatyczny rejestracji użytkownika – Selenium + Python

## Cel testu  
Celem testu jest sprawdzenie poprawności działania formularza rejestracji użytkownika w sklepie [https://demo.sellingo.pl/rejestracja](https://demo.sellingo.pl/rejestracja). Test sprawdza, czy:
- Strona rejestracji ładuje się poprawnie,
- Można zarejestrować użytkownika z unikalnym adresem e-mail i poprawnym hasłem,
- Użytkownik jest automatycznie logowany po rejestracji,
- Możliwe jest poprawne wylogowanie z konta.

## Wymagania  
- Python 3.7 lub nowszy  
- Google Chrome  
- ChromeDriver zgodny z wersją przeglądarki (w zmiennej `PATH`)  
- Biblioteki:
  - `selenium`

## Instalacja  
1. (Opcjonalnie) Utwórz środowisko wirtualne:  
   **Windows:**  
   `python -m venv venv`  
   `venv\Scripts\activate`  
   **macOS/Linux:**  
   `python3 -m venv venv`  
   `source venv/bin/activate`  

2. Zainstaluj zależności:  
   `pip install selenium`

## Uruchomienie testu  
Upewnij się, że ChromeDriver jest dostępny w systemie. Następnie uruchom test:  
`python test_registration.py`

## Dane testowe  
- Adres e-mail generowany jest losowo podczas uruchamiania testu, aby uniknąć duplikatów.  
- Hasło: `Test1234!`

## Przykładowy wynik  
Dane rejestracji:  
Email: abcd1234@example.com  
Hasło: Test1234!

Ran 1 test in 5.088s  
OK  

W przypadku błędu Selenium zwróci `Traceback` ze szczegółami.

## Struktura katalogu  
registration_test_project/  
├── test_registration.py  
├── README.md  
└── venv/ (opcjonalnie)

## Uwagi  
- Testy napisane z użyciem `unittest` oraz `selenium`.  
- Użyto `WebDriverWait`, a także kliknięć przez `JavaScript`, by ominąć dynamiczne popupy i checkboxy.  
- Jeśli selektory HTML w aplikacji ulegną zmianie, testy mogą wymagać aktualizacji.

## Autor  
Test przygotowany na potrzeby zadania rekrutacyjnego.
