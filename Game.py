# Необходимо разработать игру на Python с использованием tkinter. 
# По условиям игры, при запуске программы случайным образом выбирается число от 1 до 10.
#  Игроку предлагается ввести предполагаемое число в текстовое поле и 
# нажать кнопку “Проверить”. После этого программа должна сравнить 
# введенное значение с загаданным и показать результат через всплывающее окно. 
# Входные данные:
# - число, введенное пользователем в поле ввода
# Вычислить и вывести: 
# - совпадает ли введенное число с загаданным
# - всплывающее окно с сообщением “Ты угадал” (если число угадано) или “Неверно. Было: X” (если число не угадано)
# - если чего-то не хватает, то вывести соответствующие сообщения
# Доп.задача:
# - добавить в игру счетчик попыток

from random import*
from tkinter import*
from tkinter import messagebox

Score = randint (1,100)
attemps = 0
MAX_ATTEMPS = 6

window = Tk()
window.geometry("640x840")
window.title("Игра")

def check():
    global attemps, MAX_ATTEMPS, Score
    Getup = entry.get()
    if Getup == "":
        messagebox.showwarning ("Нет значения! Пожалуйста, введите число для проверки")
        return
    try:
        Guess = int(Getup)
    except ValueError:
        messagebox.showerror("Ошибка! Введите число")
        return
    if not (1 <= Guess <= 100):
        messagebox.showwarning("Вне диапозона. Нужно число от 1 до 100")
        return
    attemps += 1
    attemps_label["text"] = f"Попытки: {attemps}"
    if Guess == Score:
        messagebox.showinfo("Результат","Ты угадал!")
        attemps = MAX_ATTEMPS
        window.destroy()
    elif Guess < Score:
        messagebox.showinfo("Результат","Ты не угадал! Загаданное число больше")
    else:
         messagebox.showinfo("Результат","Ты не угадал! Загаданное число меньше")
    if attemps >= MAX_ATTEMPS and Guess != Score:
        messagebox.showinfo("Игра окончена!", f"Попытки закочились. Загадангое число: {Score}")
        window.destroy()

label = Label(window, text = "Угадай загаданное число от 1 до 100")
label.place(x = 20, y = 20)
entry = Entry(window,width = 20)
entry.place(x = 20, y = 65)
button = Button(window,text = "Проверить", width = 20, height = 3,command = check)
button.place(x = 20, y = 80)
attemps_label = Label (window, text = "Попытки:0")
attemps_label.place(x = 20, y = 45)


    
window.mainloop()