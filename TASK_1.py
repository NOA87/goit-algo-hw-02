# Завдання:
# Розробити програму, яка імітує приймання й обробку заявок.
# Програма повинна генерувати нові заявки з унікальним номером, 
# додавати до черги заявки, видаляти їх з черги для "обробки"
# імітуючи роботу сервісного центру

from queue import Queue
import time
# Створити чергу заявок
request_queue = Queue()
# Лічильник ID заявок
request_id_counter = 1
# Функція (створення нової заявки та додавання заявки до черги)
# Заявка — це словник з: id (унікальним номером) та description (текстовим описом)
def generate_request():
    global request_id_counter
    # Створюємо нову заявку
    request = {
        "id": request_id_counter,
        "description": f"Заявка №{request_id_counter}"
    }
    # Додаємо заявку до черги
    request_queue.put(request)
    print(f"[GENERATE] Створено та додано до черги: {request['description']}")
    # Збільшуємо лічильник для наступної заявки
    request_id_counter += 1
# Функція обробки заявок - обробляє одну заявку з черги
# Черга не пуста - обробляємо заявку; пуста - виводимо повідомлення, що нема заявок
def process_request():
    if not request_queue.empty():
        # Дістаємо заявку з черги
        request = request_queue.get()
        print(f"[PROCESS] Обробка {request['description']}...")
        # Імітація часу обробки
        time.sleep(1)
        print(f"[DONE] {request['description']} успішно оброблена.")
    else:
        print("[INFO] Черга пуста. Немає заявок для обробки.")
#Головний цикл: користувач може створювати, обробляти заявки, виходити з програми
def main():
    print("Система обробки заявок (Queue)")
    print("Команди:")
    print("  1 - створити заявку")
    print("  2 - обробити заявку")
    print("  3 - вийти")
    while True:
        command = input("\nВведіть команду (1/2/3): ").strip()
        if command == "1":
            generate_request()
        elif command == "2":
            process_request()
        elif command == "3":
            print("Вихід із програми...")
            break
        else:
            print("Невідома команда. Спробуйте ще раз.")
if __name__ == "__main__":
    main()