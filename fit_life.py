
# 1. Знакомство
user_name = input("Введите ваше имя: ")
print(f"Привет, {user_name}!")

user_age = int(input("Введите ваш возраст: "))
print(f"Привет, {user_age}!")

# 2. Сбор данных
user_weight = float(input("Введите ваш вес (в кг): "))
user_height = float(input("Введите ваш рост (в метрах, например 1.75): "))

BMI = user_weight / (user_height * user_height)

water_needed_ml = user_weight * 30          # миллилитры
water_needed_l = water_needed_ml / 1000     # литры

print(f"Привет, {user_name}!")
bmi_rounded = round(BMI, 1)
print(f"Твой Индекс Массы Тела (ИМТ): {bmi_rounded}")

water_rounded = round(water_needed_l, 3)    # 2.265
print(f"Ваша норма воды: {water_rounded} л в день ({int(water_needed_ml)} мл).")
print("Расчет окончен. Будьте здоровы!")
