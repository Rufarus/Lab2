import unittest
from utc_checker import is_valid_utc_time, find_utc_time


class TestUTCTimeRegex(unittest.TestCase):

    def test_valid_full_utc_datetime(self):
        """Проверка корректных полных дат и времени UTC."""
        valid_cases = [
            "2023-10-25T14:30:00Z",
            "1970-01-01T00:00:00Z",
            "2024-02-29T23:59:59Z",  # Високосный день (синтаксически валиден)
            "1999-12-31T12:00:00Z",
        ]
        for case in valid_cases:
            with self.subTest(case=case):
                self.assertTrue(is_valid_utc_time(case), f"Должно быть валидно: {case}")

    def test_invalid_full_utc_datetime(self):
        """Проверка некорректных дат и времени."""
        invalid_cases = [
            "2023-13-01T12:00:00Z",  # Месяц 13
            "2023-00-10T12:00:00Z",  # Месяц 00
            "2023-10-32T12:00:00Z",  # День 32
            "2023-10-00T12:00:00Z",  # День 00
            "2023-10-25T24:00:00Z",  # Час 24
            "2023-10-25T12:60:00Z",  # Минуты 60
            "2023-10-25T12:00:60Z",  # Секунды 60
            "2023-10-25 14:30:00Z",  # Пробел вместо 'T'
            "2023-10-25T14:30:00",   # Отсутствует 'Z'
            "2023-10-25T14:30:00+00:00", # Смещение вместо Z
            "23-10-25T14:30:00Z",    # Год из 2 цифр
        ]
        for case in invalid_cases:
            with self.subTest(case=case):
                self.assertFalse(is_valid_utc_time(case), f"Должно быть невалидно: {case}")

    def test_valid_time_only(self):
        """Проверка формата только времени ЧЧ:ММ:ССZ."""
        self.assertTrue(is_valid_utc_time("14:30:00Z", full_date=False))
        self.assertTrue(is_valid_utc_time("00:00:00Z", full_date=False))
        self.assertTrue(is_valid_utc_time("23:59:59Z", full_date=False))

    def test_invalid_time_only(self):
        """Проверка невалидного времени без даты."""
        self.assertFalse(is_valid_utc_time("24:00:00Z", full_date=False))
        self.assertFalse(is_valid_utc_time("12:60:00Z", full_date=False))
        self.assertFalse(is_valid_utc_time("12:30:60Z", full_date=False))
        self.assertFalse(is_valid_utc_time("14:30:00", full_date=False))

    def test_search_in_text(self):
        """Проверка поиска нескольких вхождений в тексте."""
        text = (
            "Событие началось в 2023-10-25T14:30:00Z и закончилось в 2023-10-25T16:45:00Z. "
            "Ошибочное время: 2023-10-25T25:00:00Z и 2023-13-01T10:00:00Z. "
            "Ещё одно: 2024-01-01T00:00:00Z."
        )
        expected = [
            "2023-10-25T14:30:00Z",
            "2023-10-25T16:45:00Z",
            "2024-01-01T00:00:00Z"
        ]
        self.assertEqual(find_utc_time(text), expected)

    def test_search_time_only_in_text(self):
        """Проверка поиска времени без даты в тексте."""
        text = "Метки времени: 09:15:00Z, 25:00:00Z, 18:30:45Z."
        expected = ["09:15:00Z", "18:30:45Z"]
        self.assertEqual(find_utc_time(text, full_date=False), expected)


if __name__ == '__main__':
    unittest.main()