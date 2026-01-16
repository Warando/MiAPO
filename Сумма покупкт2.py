purchase_amount = float(input("Сумма покупки: "))
age = int(input("Ваш возраст: "))
is_student = input("Вы студент? (да/нет): ").lower() == 'да'

final_amount = purchase_amount

if purchase_amount >= 1000:
  print(f"Скидка -10%")
  
if age < 25:
  print(f"Скидка дополнительно -5%")
  
if is_student:
  print(f"Скидка дополнительно -7%")
  
print(f"Итоговая сумма покупки = {final_amount}")