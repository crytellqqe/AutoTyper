from functions.options import ( # Импорты
    clear
)

templates = ["По умолчанию", "XDXD"] # Переменная список для шаблонов
template_index = 0 # Переменная, хранящая индекс для печатания выбранного шаблона

def show_templates(): # Вывод шаблонов
    for i, items in enumerate(templates, start=1):
        print(i, items)

def menu(): # Меню
    clear()

    print("***Autotyper by crytellqqe***")
    print("                  version: not released")
    print("")
    print(f"Выбранный шаблон: {templates[template_index]}")
    print("")
    print("Выбрать шаблон: CTRL + F9")
    print("Вывести список шаблонов: F10")
    print("Добавить/удалить шаблон: CTRL + F10")
    print("")
    print("Печатать один раз: F7")
    print("Печатать без остановки по кругу: F8. Для остановки зажмите DEL до выключения")
    print("")
    print("ALT + DEL для завершения программы")
    print("")

def f10_templates(): # Показать какие шаблоны есть
    clear()

    print("Шаблоны:")
    print("")
    show_templates()
    print("")
    print("Чтобы вернуться в меню, введите: меню")
    print("")

    while True:
        anything = input()

        if anything == "меню":
            menu()

            return

        else:
            clear()

            show_templates()
            print("")
            print("Неверный ввод, попробуйте еще раз")
            print("")
            print("Чтобы вернуться в меню, введите: меню")
            print("")

def template_choice(): # Функция для выбора шаблона из списка
    clear()

    global template_index

    print("Чтобы вернуться в меню, введите: меню")
    print("")
    print("Ваши шаблоны:")
    print("")
    show_templates()
    print("")
    print("Выберите шаблон:")
    print("")

    template_index = input()

    while True:
        if template_index.lower() == "меню":
                menu()
                return

        else:
            try:
                template_index = int(template_index) - 1

                menu()
                return

            except ValueError:
                clear()

                print("Чтобы вернуться в меню, введите: меню")
                print("")
                print("Ваши шаблоны:")
                print("")
                show_templates()
                print("")
                print("Введено не число!")
                print("Попробуйте еще раз")
                print("")

                template_index = input()

            except IndexError:
                clear()

                print("Чтобы вернуться в меню, введите: меню")
                print("")
                print("Ваши шаблоны:")
                print("")
                show_templates()
                print("")
                print("Шаблона под этим номером нет")
                print("Попробуйте еще раз")
                print("")

                template_index = input()

def template_management(): # Функция для управления шаблонами (добавление, удаление, перемещение)
    clear()
    
    global index_management, templates
    
    print("Добавить, удалить или переместить шаблон? Добавить/Удалить/Переместить")
    print("")
    print("Чтобы вернуться в меню, введите: меню")
    print("")

    choice = input().lower()

    while True:
        clear()

        if choice == "меню":
                menu()
                return

        elif choice == "добавить":
            while True:
                clear()

                print("Чтобы вернуться в меню, введите: меню")
                print("")
                print("Ваши шаблоны:")
                print("")
                show_templates()
                print("")
                print("Введите ваш шаблон:")
                print("")

                template_text = input()

                if template_text.lower() == "меню":
                    menu()
                    return

                clear()
                print("Чтобы вернуться в меню, введите: меню")
                print("")
                print("Ваши шаблоны:")
                print("")
                show_templates()
                print("")
                print("На какое место его поставить?")
                print("")

                while True:
                    index_management = input()

                    if index_management.lower() == "меню":
                        menu()
                        return
                    
                    try:
                        index_management = int(index_management) - 1

                        break

                    except ValueError:
                        clear()

                        print("Чтобы вернуться в меню, введите: меню")
                        print("")
                        print("Ваши шаблоны:")
                        print("")
                        show_templates()
                        print("")
                        print("Вы ввели не число!")
                        print("Так на какое место его поставить?")
                        print("")

                templates.insert(index_management, template_text)

                clear()
                print("Ваши обновленные шаблоны:")
                print("")
                show_templates()
                print("")
                print("Вернуться в меню или добавить еще один? меню/что угодно")
                print("")

                anything = input().lower()
                if anything == "меню":
                    menu()
                    return

        elif choice == "удалить":
            while True:

                clear()

                print("Чтобы вернуться в меню, введите: меню")
                print("")
                print("Ваши шаблоны:")
                print("")
                show_templates()
                print("")
                print("Какой шаблон удалить?")
                print("")

                index_management = input()

                while True:

                    if index_management.lower() == "меню":
                        menu()

                        return

                    else:
                        try:
                            index_management = int(index_management) - 1
                            templates.pop(index_management)

                            break

                        except IndexError:
                            clear()

                            print("Чтобы вернуться в меню, введите: меню")
                            print("")
                            print("Ваши шаблоны:")
                            print("")
                            show_templates()
                            print("")
                            print("Шаблона под этим номером нет. Попробуйте еще раз")
                            print("")
                            
                            index_management = input()

                        except ValueError:
                            clear()

                            print("Чтобы вернуться в меню, введите: меню")
                            print("")
                            print("Ваши шаблоны:")
                            print("")
                            show_templates()
                            print("")
                            print("Вы ввели не число. Попробуйте еще раз")
                            print("")

                            index_management = input()

                clear()
                print("Чтобы вернуться в меню, введите: меню")
                print("")
                print("Ваши обновленные шаблоны:")
                print("")
                show_templates()
                print("")
                print("Удалить еще один? меню/что угодно")
                print("")
                
                anything = input()
                if anything == "меню":
                    menu()

                    return

        elif choice == "переместить":
            while True:
                clear()
                
                print("Чтобы вернуться в меню, введите: меню")
                print("")
                print("Ваши шаблоны:")
                print("")
                show_templates()
                print("")
                print("Какой шаблон и куда вы хотите переместить?")
                print("")
                
                index_move = input("Какой? ")
                if index_move == "меню":
                    menu()
                    return
                index_place = input("Куда? ")
                if index_place == "меню":
                    menu()
                    return

                while True:
                    try:
                        index_move = int(index_move) - 1
                        index_place = int(index_place) - 1
                        if index_move < 0 or index_place < 0:
                            raise IndexError

                        moved_template = templates.pop(index_move)
                        templates.insert(index_place, moved_template)

                        clear()
                        print("Обновленные шаблоны:")
                        print("")
                        show_templates()
                        print("")
                        print("Переместить еще шаблоны или выйти в меню? меню/что угодно")
                        anything = input()
                        if anything == "меню":
                            menu()
                            return
                        break

                    except IndexError:
                        clear()

                        print("Чтобы вернуться в меню, введите: меню")
                        print("")
                        print("Ваши шаблоны:")
                        print("")
                        show_templates()
                        print("")
                        print("Нет шаблонов под этим номером!")
                        print("Какой шаблон и куда вы хотите переместить?")
                        print("")

                        index_move = input("Какой? ")
                        if index_move == "меню":
                            menu()
                            return
                        index_place = input("Куда? ")
                        if index_place == "меню":
                            menu()
                            return

                    except ValueError:
                        clear()
                        
                        print("Чтобы вернуться в меню, введите: меню")
                        print("")
                        print("Ваши шаблоны:")
                        print("")
                        show_templates()
                        print("")
                        print("Вы ввели не число!")
                        print("Какой шаблон и куда вы хотите переместить?")
                        print("")

                        index_move = input("Какой? ")
                        if index_move == "меню":
                            menu()
                            return
                        index_place = input("Куда? ")
                        if index_place == "меню":
                            menu()
                            return

        else:
            print("Чтобы вернуться в меню, введите: меню")
            print("")
            print("Неверный ввод, попробуйте еще раз")
            print("")
            print("Добавить, удалить или переместить шаблон? Добавить/Удалить/Переместить")
            print("")

            choice = input().lower()