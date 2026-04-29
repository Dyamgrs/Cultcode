from app import app, db  # импорт вашего приложения и базы данных
from models import Place  # импорт модели

# Явно создаем контекст приложения
with app.app_context():
    # Здесь можно безопасно работать с базой данных
    new_place = Place(
    name="New Cafe",
    location="City Center",
    address="123 Main St",
    price=50,
    description="ddd"
    )

    # Устанавливаем время работы как массив
    work_hours = [
        {"day": "Monday", "open": "09:00", "close": "18:00"},
        {"day": "Tuesday", "open": "09:00", "close": "18:00"},
        {"day": "Wednesday", "open": "09:00", "close": "18:00"}
    ]

    new_place.set_work_hours(work_hours)
    db.session.add(new_place)
    db.session.commit()

