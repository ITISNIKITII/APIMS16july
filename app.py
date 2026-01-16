import os
import sys
from tkinter import *

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

root = Tk()
root.title("Умный дом: Справочник")
root.geometry("850x650")

device_data = {
    "Электронный замок": {
        "Характеристики": "Тип: Биометрический\nПитание: 4 АА батарейки\nМатериал: Сталь",
        "Функции": "1. Отпечаток пальца\n2. Дистанционное открытие",
        "img": resource_path("images/lock.png"),
        "icon": resource_path("images/Icon_lock.png")
    },
    "Умная лампочка": {
        "Характеристики": "Мощность: 9Вт\nЯркость: 800 лм\nЦветов: 16 млн",
        "Функции": "1. Смена цвета\n2. Таймер включения",
        "img": resource_path("images/bulb.png"),
        "icon": resource_path("images/Icon_bulb.png")
    },
    "Система отопления": {
        "Характеристики": "Датчики: Температуры\nУправление: Wi-Fi",
        "Функции": "1. Поддержание климата\n2. Экономия",
        "img": resource_path("images/heat.png"),
        "icon": resource_path("images/Icon_heat.png")
    },
    "Автоматический полив растений": {
        "Характеристики": "Объем: 5л\nДатчик: Влажность почвы",
        "Функции": "1. Полив по расписанию\n2. Telegram-уведомления",
        "img": resource_path("images/water.png"),
        "icon": resource_path("images/Icon_water.png")
    }
}

photos = {}
btn_photos = {}

class ToolTip:
    def __init__(self, widget, text):
        self.widget = widget
        self.text = text
        self.tip_window = None
        self.widget.bind("<Enter>", self.show_tip)
        self.widget.bind("<Leave>", self.hide_tip)

    def show_tip(self, event=None):
        x = self.widget.winfo_rootx() - 120
        y = self.widget.winfo_rooty()
        self.tip_window = tw = Toplevel(self.widget)
        tw.wm_overrideredirect(True)
        tw.wm_geometry(f"+{x}+{y}")
        Label(tw, text=self.text, background="#ffffe0", relief=SOLID, borderwidth=1).pack()

    def hide_tip(self, event=None):
        if self.tip_window:
            self.tip_window.destroy()
            self.tip_window = None

def show_info(device, section):
    if device == "О программе":
        for widget in info_container.winfo_children(): widget.destroy()
        nav_frame.pack_forget()
        Label(info_container, text="О программе", font="Arial 18 bold").pack(pady=10)
        Label(info_container, text="Версия 1.5\nСправочник умного дома (Portable EXE)", font="Arial 12").pack()
        return

    for widget in info_container.winfo_children():
        widget.destroy()

    nav_frame.pack(side=BOTTOM, fill=X, pady=10)
    btn_img.config(command=lambda: show_info(device, "Изображение"))
    btn_char.config(command=lambda: show_info(device, "Характеристики"))
    btn_func.config(command=lambda: show_info(device, "Функции"))

    Label(info_container, text=f"{device}: {section}", font="Arial 18 bold").pack(pady=10)

    if section == "Изображение":
        path = device_data[device]["img"]
        if path not in photos:
            photos[path] = PhotoImage(file=path).subsample(3, 3)
        Label(info_container, image=photos[path]).pack(pady=10)
    else:
        content = device_data[device].get(section, "Информация уточняется...")
        Message(info_container, text=content, font="Arial 12", width=500).pack(pady=20)

side_panel = Frame(root, width=100, bg="#ecf0f1")
side_panel.pack(side=RIGHT, fill=Y)

content_frame = Frame(root)
content_frame.pack(side=LEFT, fill=BOTH, expand=True)

info_container = Frame(content_frame)
info_container.pack(fill=BOTH, expand=True)

nav_frame = Frame(content_frame, bg="#dee2e6")
btn_img = Button(nav_frame, text="Изображение", width=15)
btn_img.pack(side=LEFT, padx=20, pady=10, expand=True)
btn_char = Button(nav_frame, text="Характеристики", width=15)
btn_char.pack(side=LEFT, padx=20, pady=10, expand=True)
btn_func = Button(nav_frame, text="Функции", width=15)
btn_func.pack(side=LEFT, padx=20, pady=10, expand=True)

mainmenu = Menu(root)
root.config(menu=mainmenu)

filemenu = Menu(mainmenu, tearoff=0)
filemenu.add_command(label="Выход", command=root.quit)

divicemenu = Menu(mainmenu, tearoff=0)
manualmenu = Menu(mainmenu, tearoff=0)

devices = list(device_data.keys())
for dev in devices:
    sub = Menu(divicemenu, tearoff=0)
    sub.add_command(label="Изображение", command=lambda d=dev: show_info(d, "Изображение"))
    sub.add_command(label="Характеристики", command=lambda d=dev: show_info(d, "Характеристики"))
    sub.add_command(label="Функции", command=lambda d=dev: show_info(d, "Функции"))
    divicemenu.add_cascade(label=dev, menu=sub)

    manualmenu.add_command(label=dev)

    icon_path = device_data[dev]["icon"]
    btn_photos[icon_path] = PhotoImage(file=icon_path)
    btn = Button(side_panel, image=btn_photos[icon_path], command=lambda d=dev: show_info(d, "Функции"))
    btn.pack(pady=10, padx=10)
    ToolTip(btn, dev)

helpmenu = Menu(mainmenu, tearoff=0)
helpmenu.add_command(label="О программе", command=lambda: show_info("О программе", ""))

mainmenu.add_cascade(label="Файл", menu=filemenu)
mainmenu.add_cascade(label="Устройства", menu=divicemenu)
mainmenu.add_cascade(label="Инструкция", menu=manualmenu)
mainmenu.add_cascade(label="Помощь", menu=helpmenu)

root.mainloop()
