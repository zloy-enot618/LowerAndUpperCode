#Тут функцию нужную выбирает мой код
# Ну ты это ты заходи в код если че надо
#Это типо для разных финтифлюшек функции от меня
#ну давай ближе к делу. Запускай!
def lower_message():
    text = input("")
    if len(text) < 1000:
        print(f"{name}: {text.lower()}")
    elif len(text) > 1000:
        print(f"{name} - you message > 1000.")
    else:
        print("")
        

def upper_message():
    text = input("")
    if len(text) < 1000:
        print(f"{name}: {text.upper()}")
    elif len(text) > 1000:
        print(f"{name}: - your message > 1000.")
    else:
        print("")

def skip_that():
    text = input("")
    if len(text) < 1000:
        print(f"{name}: {text}")
    elif len(text) > 1000:
        print(f"{name} - your message > 1000.")
    else:
        print("")
print("Если вы напишите >= 1000, то программа ломается.")
#Там я функции писал долго-долго, а тут короче, просто выбор функции проще говоря и разброс по функциям ну по ним.
name = input("Your name:    ")
while True:
    baks = int(input("1 - lower all, 2 - UPPER ALL, 3 - skip, 4 - exit"))
    if baks == 1:
        lower_message()
    elif baks == 2:
        upper_message()
    elif baks == 3:
        skip_that()
    elif baks == 4:
        print(f"\n{name}, bye!")
        break
    else:
        print(f"{name} - I don't understand you.")
