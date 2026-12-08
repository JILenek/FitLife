# Проект FitLife - MVP версия 1.0
# Прототип трекера компании FitLife
WATER_PER_KG = 30
ML_TO_L = 1000
WT_DOCS = 40  # Ширина будущего отчета

print(
    "Привет! Я - бот, который умеет рассчитывать индекс массы тела(ИМТ)"
    " и давать рекомендации по потреблению воды.",
)

user_name = input("Как тебя зовут? ")

while True:
    try:
        user_age = int(input("Сколько тебе лет? (Например: 25) "))
        if not (1 <= user_age <= 120):
            print("Возраст не в диапазоне от 1 до 120. Попробуй еще раз.")
            continue
        break
    except ValueError:
        print("Ошибка: возраст должен быть числом (например: 25).")

while True:
    try:
        user_weight = float(input("Какой твой вес(в кг)? (Например: 60) "))
        if not (10 <= user_weight <= 300):
            print("Вес не в диапазоне от 10 до 300. Попробуй еще раз.")
            continue
        break
    except ValueError:
        print("Ошибка: вес должен быть числом (например: 60).")

while True:
    try:
        user_height = float(input("Какой твой рост? (Например: 1.75) "))
        if not (0.5 <= user_height <= 2.5):
            print("Рост не в диапазоне от 0.5 до 2.5. Попробуй еще раз.")
            continue
        break
    except ValueError:
        print("Ошибка: рост должен быть числом (например: 1.75).")

bmi = round(user_weight / (user_height ** 2), 1)  # Расчет ИМТ
water_ml = user_weight * WATER_PER_KG  # Расчет нормы воды в мл.
water_l = round(water_ml / ML_TO_L, 1)  # Преобразование из мл. в л.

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
