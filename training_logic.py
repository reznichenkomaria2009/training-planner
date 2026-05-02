import json
import os
from datetime import datetime

class Training:
    def __init__(self, t_id, t_date, t_type, duration):
        self.id = t_id
        self.date = t_date      # ГГГГ-ММ-ДД
        self.type = t_type      # бег, плавание, йога, велосипед, силовая
        self.duration = duration # в минутах

    def to_dict(self):
        return {
            "id": self.id,
            "date": self.date,
            "type": self.type,
            "duration": self.duration
        }

    @staticmethod
    def from_dict(data):
        return Training(
            data["id"], data["date"], data["type"], data["duration"]
        )

class TrainingPlanner:
    def __init__(self, filename="data/trainings.json"):
        self.filename = filename
        self.trainings = []
        self.load_data()

    def load_data(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r", encoding="utf-8") as f:
                data = json.load(f)
                self.trainings = [Training.from_dict(t) for t in data]
        else:
            self.trainings = []

    def save_data(self):
        os.makedirs(os.path.dirname(self.filename), exist_ok=True)
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump([t.to_dict() for t in self.trainings], f, ensure_ascii=False, indent=4)

    def add_training(self, date, t_type, duration):
        # Валидация
        try:
            datetime.strptime(date, "%Y-%m-%d")
        except:
            raise ValueError("Дата должна быть в формате ГГГГ-ММ-ДД")
        
        if not t_type or len(t_type.strip()) == 0:
            raise ValueError("Тип тренировки не может быть пустым")
        
        try:
            duration_val = float(duration)
            if duration_val <= 0:
                raise ValueError("Длительность должна быть положительным числом")
        except:
            raise ValueError("Длительность должна быть числом")

        new_id = max([t.id for t in self.trainings], default=0) + 1
        t = Training(new_id, date, t_type.strip(), duration_val)
        self.trainings.append(t)
        self.save_data()
        return t

    def filter_by_type(self, t_type):
        if not t_type:
            return self.trainings
        return [t for t in self.trainings if t.type.lower() == t_type.lower()]

    def filter_by_date(self, date):
        if not date:
            return self.trainings
        return [t for t in self.trainings if t.date == date]

    def get_all_types(self):
        return sorted(list(set([t.type for t in self.trainings])))