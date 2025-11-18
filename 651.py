def visitor_counter():
    unique_visitors = set()
    total_visits = 0
    print("Програма запущена. Введіть логіни (введіть 0, щоб завершити):")
    
    while True:
        login = input()
        
        if login == "0":
            break
            
        total_visits += 1
        is_new_user = login not in unique_visitors

        if is_new_user:
            unique_visitors.add(login)
        
        print(f"Поточна статистика: {total_visits} відвідувань, {len(unique_visitors)} унікальних користувачів.")
        

visitor_counter()
print("Роботу лічильника завершено.")
