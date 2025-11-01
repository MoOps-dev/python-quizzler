from api_helper import get_request
from constants import CATEGORY_API, API_QUESTIONS, CATEGORY_COUNT
from tkinter import messagebox
import html

class Quizz:
    def __init__(self, **kwargs):
        self.question_list = None
        self.ui = kwargs.get('ui')

        self.category_list = None
        self.selected_category = 0
        self.quizz_difficulty = "any"
        self.avail_count = 0
        self.score = 0
        self.question_count = 0

    def get_categories(self):
        get_response = get_request(CATEGORY_API, {})
        self.category_list = {n['name'] : n['id'] for n in get_response["trivia_categories"]}
        self.category_list = {"Any": 0, **self.category_list}

    def set_category_id(self, value):
        if self.ui.quizz_window:
            self.ui.quizz_window.destroy()
        self.selected_category = self.category_list[value]
        self.get_available_questions()

    def set_quizz_difficulty(self, value):
        if self.ui.quizz_window:
            self.ui.quizz_window.destroy()
        self.quizz_difficulty = value.lower()
        self.get_available_questions()

    def get_available_questions(self):
        if self.selected_category != 0:
            parameters = {
                'category': self.selected_category,
            }
            get_response = get_request(CATEGORY_COUNT, parameters)
            if self.quizz_difficulty == "any":
                self.avail_count = get_response['category_question_count']['total_question_count']
            else:
                self.avail_count = get_response['category_question_count'][f'total_{self.quizz_difficulty}_question_count']
        else:
            self.avail_count = 0

        self.ui.set_question_count(count=self.avail_count)

    def start(self, count):
        self.score = 0
        self.question_count = 0

        parameters = {
            'amount' : count,
        }

        if self.selected_category != 0:
            parameters['category'] = self.selected_category

        if self.quizz_difficulty != "any":
            parameters['difficulty'] = self.quizz_difficulty

        get_response = get_request(API_QUESTIONS, parameters)

        if get_response != "":
            if get_response['response_code'] == 1:
                messagebox.showerror(title="Not Enough Questions", message="The selected category does not have the requested number of questions.")
                return False
            elif get_response['response_code'] == 2:
                messagebox.showerror(title="Unknown Error", message="An unknown error has occurred! Please try again later.")
                return False
            elif get_response['response_code'] == 5:
                messagebox.showerror(title="Rate Limit", message="You can only load questions every 5 seconds.")
                return False

            self.question_list = get_response['results']
        else:
            return False

        return True

    def render_questions(self):
        if len(self.question_list) > 0:
            self.question_count += 1
            question = self.question_list[0]
            answers = [html.unescape(n) for n in question['incorrect_answers']]
            answers.append(html.unescape(question['correct_answer']))
            self.ui.render_question(type=question['type'], difficulty=question['difficulty'], category=html.unescape(question['category']), question=html.unescape(question['question']), answers=answers, score=self.score, q_count=self.question_count)
        else:
            messagebox.showinfo(title="Questions Complete", message=f"Well Done! You have completed all the current questions, your final score is {self.score}/{self.question_count}.")
            if self.ui.quizz_window:
                self.ui.quizz_window.destroy()

    def validate_answer(self, answer):
        if len(self.question_list) > 0:
            question = self.question_list[0]
            if answer == html.unescape(question['correct_answer']):
                self.score += 1
                self.ui.correct(score=self.score, q_count=self.question_count)
                del self.question_list[0]
            else:
                self.ui.wrong(score=self.score, q_count=self.question_count)
                del self.question_list[0]
        else:
            messagebox.showinfo(title="Questions Complete", message=f"Well Done! You have completed all the current questions, your final score is {self.score}/{self.question_count}.")
            if self.ui.quizz_window:
                self.ui.quizz_window.destroy()
