# Проект FitLife - MVP версия 1.0
# Прототип трекера компании FitLife
print(
    "Привет! Я - бот, который умеет рассчитывать индекс массы тела(ИМТ)"
    " и давать рекомендации по потреблению воды."
)

user_name = input("Как тебя зовут? ")
user_age = int(input("Сколько тебе лет? "))
user_weight = float(input("Какой твой вес(в кг) на данный момент? "))
user_height = float(input("Какой твой рост(в метрах, через точку)? "))

WATER_PER_KG = 30
ML_TO_L = 1000

bmi = round(user_weight / (user_height ** 2), 1)  # Расчет ИМТ
water_ml = user_weight * WATER_PER_KG  # Расчет нормы воды в мл.
water_l = round(water_ml / ML_TO_L, 1)  # Преобразование из мл. в л.

WT_DOCS = 40  # Ширина будущего отчета

print("Твой отчет готов!")
print("=" * WT_DOCS)
print(f"{'Отчет':^{WT_DOCS}}")
print("=" * WT_DOCS)
print(f"Пользователь: {user_name}")
print(f"Возраст: {user_age}")
print(f"Твой ИМТ: {bmi}")
print(f"Рекомендуемая норма воды: {water_l} л. в день")
print("=" * WT_DOCS)
print("Спасибо за обращение! Будьте здоровы!")
