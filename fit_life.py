# Проект FitLife - MVP версия 1.0


# 1. Знакомство
user_name = input(f"Введите ваше имя: ")
print(f"Привет, {user_name}!")


user_age = int(input(f"Введите ваш возраст: "))
print(f"Привет, {user_age}!")

# 2. Сбор данных

user_weight = float(
    input(f"Введите ваш вес (в кг): ")
)

user_height = float(
    input(f"Введите ваш рост (в метрах, например 1.75): ")
)



BMI = user_weight / (user_height * user_height)

water_needed = user_weight * 30

print(f"Привет, {user_name}!")
bmi_rounded = round(BMI, 1)
print(f"Твой Индекс Массы Тела (ИМТ): {bmi_rounded}")

water_rounded = round(water_needed, 0) 
print(f"Ваша норма воды: {int(water_rounded)}мл в день.")
print("Расчет окончен. Будьте здоровы!")
