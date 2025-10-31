from tkinter import *
from constants import THEME_COLOUR
from quizz_class import Quizz


class MainScreen(Tk):
    def __init__(self):
        super().__init__()

        self.count_box = None
        self.spin_var = None
        self.quizz = Quizz()
        self.quizz.get_categories()

        self.title("Quizzler")
        self.config(pady=10, padx=20, background=THEME_COLOUR)

        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        x = (screen_width - self.winfo_reqwidth()) // 2
        y = (screen_height - self.winfo_reqheight()) // 2

        self.resizable(False, False)
        self.geometry(f"390x200+{x - 160}+{y - 100}")

        welcome_label = Label(text="Please choose question preferences", background=THEME_COLOUR, highlightthickness=0, fg="white", anchor="nw", font=("Arial", 15, "bold"), pady=10)
        welcome_label.grid(row=0, column=0, columnspan=3)

        self.category_selector()
        self.difficulty_selector()
        self.count_selector()
        self.start_button()

    def category_selector(self):
        option_names = list(self.quizz.category_list.keys())

        category_label = Label(text="Category:", background=THEME_COLOUR, highlightthickness=0, fg="white", anchor="w", font=("Arial", 10, "bold"))
        category_label.grid(row=1, column=0, columnspan=1)

        selected_option = StringVar(self)
        selected_option.set(option_names[0])  # Set the default value

        category_droplist = OptionMenu(self, selected_option, *option_names, command=self.quizz.set_category_id)
        category_droplist.config(width=35, padx=20)
        category_droplist.grid(row=1, column= 1, columnspan=2)

    def difficulty_selector(self):
        option_names = ["Any", "Easy", "Medium", "Hard"]

        difficulty_label = Label(text="Difficulty:", background=THEME_COLOUR, highlightthickness=0, fg="white", anchor="w", font=("Arial", 10, "bold"), pady=10)
        difficulty_label.grid(row=2, column=0, columnspan=1)

        selected_option = StringVar(self)
        selected_option.set(option_names[0])  # Set the default value

        difficulty_droplist = OptionMenu(self, selected_option, *option_names, command=self.quizz.set_quizz_difficulty)
        difficulty_droplist.config(width=35, padx=20)
        difficulty_droplist.grid(row=2, column=1, columnspan=2)

    def count_selector(self):
        difficulty_label = Label(text="Count:", background=THEME_COLOUR, highlightthickness=0, fg="white", anchor="center", font=("Arial", 10, "bold"), pady=10)
        difficulty_label.grid(row=3, column=0)

        self.spin_var = IntVar(value=10)  # Start at 1

        self.count_box = Spinbox(
            self,
            from_=10,  # Minimum value
            to=100,  # Maximum value
            width=8,
            textvariable=self.spin_var,  # Link to the IntVar
            font=("Arial", 13),
        )
        self.count_box.grid(row=3, column=1)

    def start_button(self):
        start_button = Button(self, text="Start", width=25, command=self.quizz.start(self.spin_var.get()))
        start_button.grid(row=3, column= 2, columnspan=3, padx=10)