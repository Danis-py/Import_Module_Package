from application.salary import calculate_saslary
from application.db.people import get_employees
from datetime import datetime
if __name__ == '__main__':
    print("Запуск программы 'Бухгалтерия'")
    print(f"Текущая дата и время: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    calculate_saslary()
    get_employees()
    print("Программа завершена.")