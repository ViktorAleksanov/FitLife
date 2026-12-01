
# 1. Знакомство
user_name = input("Введите ваше имя: ")

print(f"Привет, {user_name}!")  

user_age = int(input("Введите ваш возраст: "))
print(f"Привет, {user_age}!")

# 2. Сбор данных
user_weight = float(input( 
    "Введите ваш вес (в кг), например 72.5: "))

user_height = float(input( 
    "Введите ваш рост (в метрах, например 1.75): "))

BMI = user_weight / (user_height * user_height) 
ML_IN_KG = 30
ML_IN_LITER = 1000

water_l = user_weight * ML_IN_KG / ML_IN_LITER

print(f"Привет, {user_name}!")
bmi_rounded = round(BMI, 1) 
print(f"Твой Индекс Массы Тела (ИМТ): {bmi_rounded}")

# Округляем литры и выводим в литрах
water_rounded = round(water_l, 3)
print(f"Ваша норма воды: {water_rounded} литров в день.")
print("Расчет окончен. Будьте здоровы!")
