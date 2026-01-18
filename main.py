import os
from tkinter import *
from tkinter import messagebox
from PIL import ImageTk, Image


class CrossroadsApp(Tk):
    def __init__(self):
        super().__init__()
        self.title("Обучение правилам дорожного движения")
        IMAGES_DIR = os.path.join(os.path.dirname(__file__), 'images')

        # Устанавливаем иконку приложения
        icon_path = os.path.join(IMAGES_DIR, 'welcome_icon.ico')
        if os.path.exists(icon_path):
            self.iconbitmap(icon_path)

        # Приветствие при запуске
        self.show_welcome_message()

        # Словарь категорий и соответствующих изображений
        self.categories = {
            'light_red': ['traffic_light_red'],
            'light_yellow': ['traffic_light_yellow'],
            'light_green': ['traffic_light_green'],
            'cross_regulated': ['regulated_crossroad'],
            'cross_unregulated': ['unregulated_crossroad'],
            'sign_straight': ['straight_ahead'],
            'sign_no_parking': ['no_parking']
        }

        # Хранение состояний: текущий список изображений и индекс выбранного элемента
        self.current_images = None
        self.current_index = 0

        # Создаем основное меню
        menu_bar = Menu(self)
        file_menu = Menu(menu_bar, tearoff=0)
        lights_menu = Menu(menu_bar, tearoff=0)
        roads_menu = Menu(menu_bar, tearoff=0)
        signs_menu = Menu(menu_bar, tearoff=0)

        # Подменю для каждого типа объектов
        file_menu.add_command(label="Выход", command=self.quit)
        lights_menu.add_command(label="Красный светофор", command=lambda: self.load_category('light_red', IMAGES_DIR))
        lights_menu.add_command(label="Желтый светофор", command=lambda: self.load_category('light_yellow', IMAGES_DIR))
        lights_menu.add_command(label="Зеленый светофор", command=lambda: self.load_category('light_green', IMAGES_DIR))

        roads_menu.add_command(label="Регулируемый перекресток",
                               command=lambda: self.load_category('cross_regulated', IMAGES_DIR))
        roads_menu.add_command(label="Нерегулируемый перекресток",
                               command=lambda: self.load_category('cross_unregulated', IMAGES_DIR))

        signs_menu.add_command(label="Движение прямо", command=lambda: self.load_category('sign_straight', IMAGES_DIR))
        signs_menu.add_command(label="Стоянка запрещена",
                               command=lambda: self.load_category('sign_no_parking', IMAGES_DIR))

        # Добавляем меню в панель меню
        menu_bar.add_cascade(label="Файл", menu=file_menu)
        menu_bar.add_cascade(label="Светофоры", menu=lights_menu)
        menu_bar.add_cascade(label="Перекрестки", menu=roads_menu)
        menu_bar.add_cascade(label="Знаки", menu=signs_menu)

        self.config(menu=menu_bar)

        # Основная область отображения картинок и текста
        self.main_frame = Frame(self)
        self.main_frame.pack(fill=BOTH, expand=True)

        # Картинка и описание
        self.img_label = Label(self.main_frame)
        self.description_label = Label(self.main_frame)
        self.img_label.grid(row=0, columnspan=2)
        self.description_label.grid(row=1, columnspan=2)

        # Кнопки навигации
        prev_button = Button(self.main_frame, text="Назад", command=self.prev_image)
        next_button = Button(self.main_frame, text="Вперед", command=self.next_image)
        prev_button.grid(row=2, column=0, sticky='w')
        next_button.grid(row=2, column=1, sticky='e')

    def load_category(self, category_key, images_dir):
        """Выбор нужной категории и установка начального индекса"""
        self.current_images = self.categories.get(category_key, [])
        self.current_index = 0
        if self.current_images:
            self.show_current_image(images_dir)

    def show_current_image(self, images_dir):
        """Показ активного изображения и соответствующее описание"""
        if not self.current_images or self.current_index >= len(self.current_images):
            return

        current_image_name = self.current_images[self.current_index]
        img_path = os.path.join(images_dir, f"{current_image_name}.jpg")
        img = Image.open(img_path).resize((400, 300))
        photo_img = ImageTk.PhotoImage(img)

        self.img_label.configure(image=photo_img)
        self.img_label.image = photo_img

        # Описание для каждой картинки
        desc_text = {
            'traffic_light_red': 'Красный сигнал запрещает движение.',
            'traffic_light_yellow': 'Желтый предупреждает о смене сигнала.',
            'traffic_light_green': 'Зелёный разрешает проезд.',
            'regulated_crossroad': 'Регулируется светофором.',
            'unregulated_crossroad': 'Переход осуществляется осторожно.',
            'straight_ahead': 'Можно двигаться только прямо.',
            'no_parking': 'Здесь нельзя парковаться.'
        }
        self.description_label['text'] = desc_text.get(current_image_name, '')

    def prev_image(self):
        """Навигация назад по изображениям"""
        if self.current_images and self.current_index > 0:
            self.current_index -= 1
            self.show_current_image(IMAGES_DIR)

    def next_image(self):
        """Навигация вперед по изображениям"""
        if self.current_images and self.current_index + 1 < len(self.current_images):
            self.current_index += 1
            self.show_current_image(IMAGES_DIR)

    def show_welcome_message(self):
        messagebox.showinfo("Добро пожаловать", "Приветствуем вас в программе обучения ПДД!")


if __name__ == "__main__":
    app = CrossroadsApp()
    app.geometry("800x600")  # Размер окна
    app.mainloop()