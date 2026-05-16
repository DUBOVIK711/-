name = input("Введите имя: ").strip()
phone = input("Введите телефон: ").strip()

if not phone:
    print("Телефон не может быть пустым")
    raise SystemExit(1)

with open("leads.csv", "a", encoding="utf-8", newline="") as file:
    file.write(f"{name},{phone}\n")

print("Сохранено")
