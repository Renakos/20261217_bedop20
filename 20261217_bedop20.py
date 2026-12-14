import json
import os


class Record:
    def __init__(self, date, exercise, duration):
        self.date = date
        self.exercise = exercise.strip()
        self.duration = duration

    def isValid(self):
        if len(self.date) != 10 or self.date[4] != "-" or self.date[7] != "-":
            return False

        parts = self.date.split("-")

        if not all(part.isdigit() for part in parts):
            return False

        year, month, day = map(int, parts)

        if month < 1 or month > 12:
            return False

        leap_year = year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)
        days_in_month = [
            31,
            29 if leap_year else 28,
            31,
            30,
            31,
            30,
            31,
            31,
            30,
            31,
            30,
            31,
        ]

        if day < 1 or day > days_in_month[month - 1]:
            return False

        if self.exercise == "":
            return False

        if not isinstance(self.duration, int) or self.duration <= 0:
            return False

        return True


class Workout:
    FILENAME = "workouts.json"

    def __init__(self):
        self.records = []
        self.loadRecords()

    def loadRecords(self):
        if not os.path.exists(self.FILENAME):
            return

        with open(self.FILENAME, "r", encoding="utf-8") as file:
            data = json.load(file)

        for item in data:
            record = Record(item["date"], item["exercise"], item["duration"])

            if record.isValid():
                self.records.append(record)

    def saveRecords(self):
        data = []

        for record in self.records:
            data.append(
                {
                    "date": record.date,
                    "exercise": record.exercise,
                    "duration": record.duration,
                }
            )

        with open(self.FILENAME, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)

    def addRecord(self, record):
        if not record.isValid():
            print("Ошибка: проверьте дату, название упражнения и длительность.")
            return False

        self.records.append(record)
        self.saveRecords()
        return True

    def getRecords(self, date=None):
        if date is None:
            return self.records.copy()

        return [record for record in self.records if record.date == date]

    def minSum(self, date):
        total = 0

        for record in self.records:
            if record.date == date:
                total += record.duration

        return total

    def exit(self):
        self.saveRecords()
        print("Программа завершена.")


workout = Workout()

workout.addRecord(Record("2026-12-14", "Бег", 30))
workout.addRecord(Record("2026-12-15", "Приседания", 15))

print("Всего минут за день ", workout.minSum("2026-12-14"))

for record in workout.getRecords():
    print(record.date, record.exercise, record.duration, "мин")
