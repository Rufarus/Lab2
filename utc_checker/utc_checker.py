import re
import requests

# Регулярное выражение для поиска корректного UTC времени (ISO 8601)
UTC_REGEX = re.compile(
    r'\b(?P<year>\d{4})-(?P<month>0[1-9]|1[0-2])-(?P<day>0[1-9]|[12]\d|3[01])'
    r'T(?P<hour>[01]\d|2[0-3]):(?P<minute>[0-5]\d):(?P<second>[0-5]\d)Z\b'
)

# Упрощенное выражение (только время ЧЧ:ММ:ССZ)
TIME_ONLY_REGEX = re.compile(r'\b(?:[01]\d|2[0-3]):[0-5]\d:[0-5]\dZ\b')


def find_utc_time(text: str, full_date: bool = True) -> list[str]:
    """
    Находит все синтаксически корректные строки времени UTC в тексте.
    :param text: Входной текст для поиска.
    :param full_date: Если True — ищет полный формат ГГГГ-ММ-ДДTЧЧ:ММ:ССZ,
                      если False — только ЧЧ:ММ:ССZ.
    :return: Список найденных совпадений.
    """
    pattern = UTC_REGEX if full_date else TIME_ONLY_REGEX
    return pattern.findall(text) if not full_date else [m.group(0) for m in pattern.finditer(text)]


def is_valid_utc_time(text: str, full_date: bool = True) -> bool:
    """
    Проверяет, является ли вся строка целиком корректным временем UTC.
    """
    pattern = UTC_REGEX if full_date else TIME_ONLY_REGEX
    return pattern.fullmatch(text.strip()) is not None


def check_from_input():
    """Пользовательский ввод."""
    user_input = input("Введите строку для проверки на UTC время: ")
    if is_valid_utc_time(user_input):
        print("Строка является корректным временем UTC.")
    else:
        print("Строка НЕ является корректным временем UTC.")


def check_from_url(url: str):
    """Поиск информации на веб-странице по URL."""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        found = find_utc_time(response.text)
        print(f"Найдено совпадений на странице ({len(found)}):")
        for item in found:
            print(" -", item)
    except requests.RequestException as e:
        print(f"Ошибка при загрузке URL: {e}")


def check_from_file(filepath: str):
    """Поиск информации в загруженном файле."""
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            content = file.read()
        found = find_utc_time(content)
        print(f"Найдено совпадений в файле ({len(found)}):")
        for item in found:
            print(" -", item)
    except FileNotFoundError:
        print(f"Файл {filepath} не найден.")
    except Exception as e:
        print(f"Ошибка при чтении файла: {e}")


if __name__ == "__main__":
    print("Выберите режим работы:")
    print("1 - Проверка пользовательского ввода")
    print("2 - Поиск по URL")
    print("3 - Поиск в файле")
    
    choice = input("Ваш выбор (1/2/3): ").strip()
    
    if choice == '1':
        check_from_input()
    elif choice == '2':
        url = input("Введите URL: ").strip()
        check_from_url(url)
    elif choice == '3':
        path = input("Введите путь к файлу: ").strip()
        check_from_file(path)
    else:
        print("Неверный выбор.")