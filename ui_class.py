import random
from tkinter import *

from click import command

from constants import THEME_COLOUR, STICKY
from quizz_class import Quizz


class MainScreen(Tk):
    def __init__(self):
        super().__init__()

        self.score_label = None
        self.cat_text = None
        self.diff_text = None
        self.question_text = None
        self.canvas = None
        self.quizz_window = None
        self.count_box = None
        self.spin_var = None
        self.btn_list = []
        self.quizz_brain = Quizz(ui=self)
        self.quizz_brain.get_categories()

        self.title("Quizzler")
        self.config(pady=10, padx=10, background=THEME_COLOUR)

        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        x = (screen_width - self.winfo_reqwidth()) // 2
        y = (screen_height - self.winfo_reqheight()) // 2

        self.resizable(False, False)
        self.geometry(f"390x200+{x - 140}+{y - 100}")

        welcome_label = Label(text="Welcome to Quizzler!", background=THEME_COLOUR, highlightthickness=0, fg="white", anchor="nw", font=("Arial", 15, "bold"), pady=10)
        welcome_label.grid(row=0, column=0, columnspan=3, sticky="n", padx= 10)

        self.category_selector()
        self.difficulty_selector()
        self.count_selector()
        self.start_button()

        self.available_q = Label(text="", background=THEME_COLOUR, highlightthickness=0, fg="white", anchor="nw")
        self.available_q.grid(row=4, column=2, columnspan=2)

    def category_selector(self):
        option_names = list(self.quizz_brain.category_list.keys())

        category_label = Label(text="Category:", background=THEME_COLOUR, highlightthickness=0, fg="white", anchor="w", font=("Arial", 10, "bold"))
        category_label.grid(row=1, column=0, columnspan=1, sticky="w", padx= 10)

        selected_option = StringVar(self)
        selected_option.set(option_names[0])  # Set the default value

        category_droplist = OptionMenu(self, selected_option, *option_names, command=self.quizz_brain.set_category_id)
        category_droplist.config(width=33, padx=20)
        category_droplist.grid(row=1, column= 1, columnspan=2)

    def difficulty_selector(self):
        option_names = ["Any", "Easy", "Medium", "Hard"]

        difficulty_label = Label(text="Difficulty:", background=THEME_COLOUR, highlightthickness=0, fg="white", anchor="w", font=("Arial", 10, "bold"), pady=10)
        difficulty_label.grid(row=2, column=0, columnspan=1, sticky="w", padx= 10)

        selected_option = StringVar(self)
        selected_option.set(option_names[0])  # Set the default value

        difficulty_droplist = OptionMenu(self, selected_option, *option_names, command=self.quizz_brain.set_quizz_difficulty)
        difficulty_droplist.config(width=33, padx=20)
        difficulty_droplist.grid(row=2, column=1, columnspan=2)

    def count_selector(self):
        difficulty_label = Label(text="Count:", background=THEME_COLOUR, highlightthickness=0, fg="white", anchor="center", font=("Arial", 10, "bold"), pady=10)
        difficulty_label.grid(row=3, column=0, sticky="w", padx= 10)

        self.spin_var = IntVar(value=10)  # Start at 1

        self.count_box = Spinbox(
            self,
            from_=10,  # Minimum value
            to=50,  # Maximum value
            width=8,
            textvariable=self.spin_var,  # Link to the IntVar
            font=("Arial", 13),
        )
        self.count_box.grid(row=3, column=1)

    def start_button(self):
        start_button = Button(self, text="Start", width=24, command=self.start_quizz)
        start_button.grid(row=3, column= 2, columnspan=3, padx=8)

    def start_quizz(self):
        if not self.quizz_window:
            if self.quizz_brain.start(self.spin_var.get()):
                self.quizz_window = Toplevel(self)
                self.quizz_window.title("Quizzler")
                self.quizz_window.resizable(False, False)
                self.quizz_window.config(background=THEME_COLOUR, padx=20, pady=20)
                self.quizz_window.wm_transient(self)
                self.quizz_window.bind("<Destroy>", self.destroy_child)

                x = self.winfo_x()
                y = self.winfo_y()
                self.quizz_window.geometry(f"440x400+{x + 400}+{y - 0}")

                source_label = Label(self.quizz_window, text=f"Source: opentdb.com",
                                     background=THEME_COLOUR, highlightthickness=0, fg="white", anchor="w",
                                     font=("Arial", 10, "bold"))
                source_label.grid(row=0, column=0, columnspan=1, pady=10, sticky="w")

                self.render_score()
                self.render_canvas()
                self.quizz_brain.render_questions()
        else:
            self.quizz_window.destroy()
            self.destroy_child("")

    def render_score(self):
        self.score_label = Label(self.quizz_window, text=f"Current Score: {self.quizz_brain.score}", background=THEME_COLOUR, highlightthickness=0, fg="white", anchor="center", font=("Arial", 10, "bold"))
        self.score_label.grid(row=0, column= 1, columnspan=3, pady=10, sticky="e")

    def render_canvas(self):
        self.canvas = Canvas(self.quizz_window, width=400, height=200)
        self.canvas.grid(row=1, column=0, columnspan=3)

        self.question_text = self.canvas.create_text(200, 100, text="", anchor="center",
                                                justify="center", width=380, font=("Arial", 16))

        self.diff_text = self.canvas.create_text(200, 20, text="", anchor="center", font=("Arial", 10))
        self.cat_text = self.canvas.create_text(200, 180, text="", anchor="center", font=("Arial", 10))

    def move_child_with_parent(self, event):
        if self.quizz_window is not None:
            x = self.winfo_x()
            y = self.winfo_y()
            self.quizz_window.geometry(f"440x400+{x + 400}+{y - 0}")

    def destroy_child(self, event):
        if self.quizz_window and not isinstance(event.widget, Button):
             self.quizz_window = None

    def set_question_count(self, count):
        if count != 0:
            self.available_q.config(text=f"Available Questions: {count}")
        else:
            self.available_q.config(text="")

    def render_question(self, **kwargs):
        self.score_label.config(text=f"Current Score: {kwargs.get('score')}/{kwargs.get('q_count')}")

        self.canvas.itemconfig(self.diff_text, text=f"Difficulty: {kwargs.get("difficulty").title()}")
        self.canvas.itemconfig(self.question_text, text=kwargs.get("question"))
        self.canvas.itemconfig(self.cat_text, text=f"Category: ({kwargs.get("category")})")

        self.render_multiple(kwargs.get('answers'))

    def render_multiple(self, answers):
        random.shuffle(answers)
        self.btn_list = []

        if self.quizz_window:
            for n in range(len(answers)):
                btn = Button(self.quizz_window, text=answers[n], width=27, anchor="center", command=lambda index=n: self.quizz_brain.validate_answer(answers[index]))
                if n < 2:
                    btn.grid(row=3, column=n, columnspan=2, pady=20, sticky=STICKY[n])
                else:
                    btn.grid(row=4, column=n-2, columnspan=2, sticky=STICKY[n])

                self.btn_list.append(btn)

    def correct(self, score, q_count):
        self.score_label.config(text=f"Current Score: {score}/{q_count}")
        self.canvas.config(bg="lightGreen")
        self.canvas.after(300, self.next_question)

    def wrong(self, score, q_count):
        self.score_label.config(text=f"Current Score: {score}/{q_count}")
        self.canvas.config(bg="orangeRed")
        self.canvas.after(300, self.next_question)

    def next_question(self):
        for btn in self.btn_list:
            btn.destroy()
        self.canvas.config(bg="White")
        self.quizz_brain.render_questions()
