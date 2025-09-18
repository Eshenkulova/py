# -1-
# abuturient = [
#     {'name': 'Radomir', 'OPT':110, 'gender':'male'},
# ]
# def create(lst):
#     name = input("Введите имя: ")
#     opt = int(input("Введите номер (OPT): "))
    
#     found = False

#     for i in lst:
#         if i['name'].lower() == name.lower():
#             found = True
#             print(f"Контакт с именем {name} уже существует.")
#             add = input("Добавить новый номер к существующему? (да/нет): ")
#             if add.lower() == 'да':
            
#                 if type(i['OPT']) == list:
#                     i['OPT'].append(opt)
#                 else:
#                     i['OPT'] = [i['OPT'], opt]
#                 print("Номер добавлен.")
#             break

#     if not found:
#         gender = input("Введите пол (male/female): ")
#         lst.append({'name': name, 'OPT': opt, 'gender': gender})
#         print("Контакт добавлен.")

# create(abuturient)

# for i in abuturient:
#     print(i)

# # -2-

# def edit(lst):
#     name = input("Введите имя для изменения: ").strip()
#     for contact in lst:
#         if contact['name'].lower() == name.lower():
#             new_name = input("Введите новое имя: ").strip()
#             new_opt_str = input("Введите новый номер (OPT): ").strip()

#             if not new_opt_str.isdigit():
#                 print("Номер должен быть числом. Изменение отменено.")
#                 return
#             new_opt = int(new_opt_str)

#             for c in lst:
#                 if c != contact:
#                     if c['name'].lower() == new_name.lower():
#                         print("Такое имя уже есть в списке. Изменение отменено.")
#                         return
#                     if c['OPT'] == new_opt:
#                         print("Такой номер уже есть в списке. Изменение отменено.")
#                         return

#             contact['name'] = new_name
#             contact['OPT'] = new_opt
#             print("Контакт успешно изменён.")
#             return

#     print("Контакт с таким именем не найден.")


# edit(abuturient)

# print("\nТекущий список контактов:")
# for c in abuturient:
#     print(c)

# # -3-

# def delete(lst):
#     name = input("Введите имя контакта для удаления: ").strip()
#     for i, contact in enumerate(lst):
#         if contact['name'].lower() == name.lower():
#             lst.pop(i)
#             print(f"Контакт '{name}' удалён.")
#             return
#     print(f"Контакт с именем '{name}' не найден.")
# delete(abuturient)

# print("\nОставшиеся контакты:")
# for c in abuturient:
#     print(c)


# -4-

abuturient = [
    {'name': 'Radomir', 'OPT': 110, 'gender': 'male'},
]

def show_contacts(lst):
    print("\nКонтакты:")
    for c in lst:
        print(f"{c['name']} - {c['OPT']}")

def create(lst):
    name = input("Имя: ")
    opt = input("результат: ")
    if not opt.isdigit():
        print("результат должен быть числом.")
        return
    opt = int(opt)
    for c in lst:
        if c['name'].lower() == name.lower():
            print("Такой контакт уже есть.")
            return
    lst.append({'name': name, 'OPT': opt, 'gender': 'male'})  

def edit(lst):
    name = input("Имя для редактирования: ")
    for c in lst:
        if c['name'].lower() == name.lower():
            new_name = input("Новое имя: ")
            new_opt = input("Новый результат: ")
            if not new_opt.isdigit():
                print("результат должен быть числом.")
                return
            new_opt = int(new_opt)
            for x in lst:
                if x != c and (x['name'].lower() == new_name.lower() or x['OPT'] == new_opt):
                    print("Такое имя или результат уже есть.")
                    return
            c['name'] = new_name
            c['OPT'] = new_opt
            print("Контакт изменён.")
            return
    print("Контакт не найден.")

def delete(lst):
    name = input("Имя для удаления: ")
    for i, c in enumerate(lst):
        if c['name'].lower() == name.lower():
            lst.pop(i)
            print("Контакт удалён.")
            return
    print("Контакт не найден.")

while True:
    show_contacts(abuturient)
    print("\n1 - Добавить\n2 - Изменить\n3 - Удалить\n4 - Выход")
    cmd = input("Выберите действие: ")
    if cmd == '1':
        create(abuturient)
    elif cmd == '2':
        edit(abuturient)
    elif cmd == '3':
        delete(abuturient)
    elif cmd == '4':
        print("Выход")
        break
    else:
        print("Неверная команда")
