import random
from tkinter import *
from constants import THEME_COLOUR, STICKY
from quizz_class import Quizz


class MainScreen(Tk):
    """Handles all the UI elements and windows, also perform UI changes"""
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

        self.quizz_brain = Quizz(ui=self) # create an instance of the quizz brain to use it within the UI
        self.quizz_brain.get_categories() # request all category types from the quizz brain

        self.title("Quizzler")
        self.config(pady=10, padx=10, background=THEME_COLOUR)

        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        x = (screen_width - self.winfo_reqwidth()) // 2
        y = (screen_height - self.winfo_reqheight()) // 2

        self.resizable(False, False)
        self.geometry(f"390x200+{x - 140}+{y - 100}") # define window size and position on the screen

        welcome_label = Label(text="Welcome to Quizzler!", background=THEME_COLOUR, highlightthickness=0, fg="white", anchor="nw", font=("Arial", 15, "bold"), pady=10)
        welcome_label.grid(row=0, column=0, columnspan=3, sticky="n", padx= 10)

        self.category_selector() # create category option menu
        self.difficulty_selector() # create difficulty option menu
        self.count_selector() # create question count spinbox
        self.start_button() # create the start button

        self.available_q = Label(text="", background=THEME_COLOUR, highlightthickness=0, fg="white", anchor="nw") # text info for the available number of questions
        self.available_q.grid(row=4, column=2, columnspan=2)

    def category_selector(self):
        """Creates category option menu and render it on the screen"""
        option_names = list(self.quizz_brain.category_list.keys())

        category_label = Label(text="Category:", background=THEME_COLOUR, highlightthickness=0, fg="white", anchor="w", font=("Arial", 10, "bold"))
        category_label.grid(row=1, column=0, columnspan=1, sticky="w", padx= 10)

        selected_option = StringVar(self)
        selected_option.set(option_names[0])  # Set the default value

        category_droplist = OptionMenu(self, selected_option, *option_names, command=self.quizz_brain.set_category_id)
        category_droplist.config(width=33, padx=20)
        category_droplist.grid(row=1, column= 1, columnspan=2)

    def difficulty_selector(self):
        """Creates difficulty option menu and render it on the screen"""
        option_names = ["Any", "Easy", "Medium", "Hard"]

        difficulty_label = Label(text="Difficulty:", background=THEME_COLOUR, highlightthickness=0, fg="white", anchor="w", font=("Arial", 10, "bold"), pady=10)
        difficulty_label.grid(row=2, column=0, columnspan=1, sticky="w", padx= 10)

        selected_option = StringVar(self)
        selected_option.set(option_names[0])  # Set the default value

        difficulty_droplist = OptionMenu(self, selected_option, *option_names, command=self.quizz_brain.set_quizz_difficulty)
        difficulty_droplist.config(width=33, padx=20)
        difficulty_droplist.grid(row=2, column=1, columnspan=2)

    def count_selector(self):
        """Creates a spinbox to choose the number of the questions the user wants"""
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
        """Creates the start button"""
        start_button = Button(self, text="Start", width=24, command=self.open_quizz_window)
        start_button.grid(row=3, column= 2, columnspan=3, padx=8)

    def open_quizz_window(self):
        """Creates the child window 'quizz window' and its elements"""
        if not self.quizz_window:
            if self.quizz_brain.start(self.spin_var.get()):
                self.quizz_window = Toplevel(self)
                self.quizz_window.title("Quizzler")
                self.quizz_window.resizable(False, False)
                self.quizz_window.config(background=THEME_COLOUR, padx=20, pady=20)
                self.quizz_window.wm_transient(self)
                self.quizz_window.bind("<Destroy>", self.destroy_child) # bind destroy event

                x = self.winfo_x()
                y = self.winfo_y()
                self.quizz_window.geometry(f"440x400+{x + 400}+{y - 0}") # change size and position

                source_label = Label(self.quizz_window, text=f"Source: opentdb.com",
                                     background=THEME_COLOUR, highlightthickness=0, fg="white", anchor="w",
                                     font=("Arial", 10, "bold"))
                source_label.grid(row=0, column=0, columnspan=1, pady=10, sticky="w")

                self.render_score() # create the score text
                self.render_canvas() # create the canvas to display the question on
                self.quizz_brain.render_questions() # display a quesstion
        else:
            self.quizz_window.destroy()

    def render_score(self):
        """Create score text and display it on quizz window"""
        self.score_label = Label(self.quizz_window, text=f"Current Score: {self.quizz_brain.score}", background=THEME_COLOUR, highlightthickness=0, fg="white", anchor="center", font=("Arial", 10, "bold"))
        self.score_label.grid(row=0, column= 1, columnspan=3, pady=10, sticky="e")

    def render_canvas(self):
        """create a canvas and display it on score window"""
        self.canvas = Canvas(self.quizz_window, width=400, height=200)
        self.canvas.grid(row=1, column=0, columnspan=3)

        self.question_text = self.canvas.create_text(200, 100, text="", anchor="center", justify="center", width=380, font=("Arial", 16)) # create question text holder on the canvas
        self.diff_text = self.canvas.create_text(200, 20, text="", anchor="center", font=("Arial", 10)) # create difficulty text holder on the canvas
        self.cat_text = self.canvas.create_text(200, 180, text="", anchor="center", font=("Arial", 10)) # create category text holder on the canvas

    def move_child_with_parent(self, event):
        """Bind function to tie the quizz window movement to the main window movement"""
        if self.quizz_window is not None:
            x = self.winfo_x()
            y = self.winfo_y()
            self.quizz_window.geometry(f"440x400+{x + 400}+{y - 0}") # change size and position related to the main window 'Self'

    def destroy_child(self, event):
        """Destroy event binding for the quizz window"""
        if self.quizz_window and not isinstance(event.widget, Button): # is the destroy event widget isn't a button clear the quizz window variable
             self.quizz_window = None

    def set_question_count(self, count):
        """Display available question count on the main window"""
        if count != 0:
            self.available_q.config(text=f"Available Questions: {count}")
        else:
            self.available_q.config(text="")

    def render_question(self, **kwargs):
        """Display the question text and its information"""
        self.score_label.config(text=f"Current Score: {kwargs.get('score')}/{kwargs.get('q_count')}")

        self.canvas.itemconfig(self.diff_text, text=f"Difficulty: {kwargs.get("difficulty").title()}")
        self.canvas.itemconfig(self.question_text, text=kwargs.get("question"))
        self.canvas.itemconfig(self.cat_text, text=f"Category: ({kwargs.get("category")})")

        self.render_multiple(kwargs.get('answers')) # create buttons for the answer options

    def render_multiple(self, answers):
        """Creates buttons for the available answers"""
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
        """Updates the score and question count on the quizz window and gives feedback about the current question"""
        self.score_label.config(text=f"Current Score: {score}/{q_count}")
        self.canvas.config(bg="lightGreen")
        self.canvas.after(300, self.next_question)

    def wrong(self, score, q_count):
        """Updates the score and question count on the quizz window and gives feedback about the current question"""
        self.score_label.config(text=f"Current Score: {score}/{q_count}")
        self.canvas.config(bg="orangeRed")
        self.canvas.after(300, self.next_question)

    def next_question(self):
        """Requests the next question from the quizz brain"""
        for btn in self.btn_list: # destroy all answer buttons for the previous question
            btn.destroy()
        self.canvas.config(bg="White")
        self.quizz_brain.render_questions()
