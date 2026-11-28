from salon import appointments, create_appointment


def run_task1_check1() -> None:
    appointments.clear()
    create_appointment("Иванова А.А.", 1, 1, "10:00")
    create_appointment("Петрова А.А.", 1, 1, "11:00")
    print("Список записей:")
    for appointment in appointments:
        print(appointment.client_name, appointment.time)


def run_task1_check2() -> None:
    appointments.clear()
    create_appointment("", 1, 1, "12:00")
    print(len(appointments))


def run_task2_check1() -> None:
    appointments.clear()
    create_appointment("Иванова А.А.", 1, 1, "10:00")
    create_appointment("Петрова А.А.", 1, 1, "11:00")
    print("Список записей:")
    for appointment in appointments:
        print(appointment.client_name, appointment.time)


def run_task2_check2() -> None:
    appointments.clear()
    create_appointment("Сидорова А.А.", 1, 1, "00:00")
    print(len(appointments))


if __name__ == "__main__":
    print("=== Задание 1, проверка 1 ===")
    run_task1_check1()
    print()
    print("=== Задание 1, проверка 2 ===")
    run_task1_check2()
    print()
    print("=== Задание 2, проверка 1 ===")
    run_task2_check1()
    print()
    print("=== Задание 2, проверка 2 ===")
    run_task2_check2()
