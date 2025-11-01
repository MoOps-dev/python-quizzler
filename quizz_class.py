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
        self.question_count = 0
        self.score = 0

    def get_categories(self):
        get_response = get_request(CATEGORY_API, {})
        self.category_list = {n['name'] : n['id'] for n in get_response["trivia_categories"]}
        self.category_list = {"Any": 0, **self.category_list}

    def set_category_id(self, value):
        self.selected_category = self.category_list[value]
        self.get_available_questions()

    def set_quizz_difficulty(self, value):
        self.quizz_difficulty = value.lower()
        self.get_available_questions()

    def get_available_questions(self):
        if self.selected_category != 0:
            parameters = {
                'category': self.selected_category,
            }
            get_response = get_request(CATEGORY_COUNT, parameters)
            if self.quizz_difficulty == "any":
                self.question_count = get_response['category_question_count']['total_question_count']
            else:
                self.question_count = get_response['category_question_count'][f'total_{self.quizz_difficulty}_question_count']
        else:
            self.question_count = 0

        self.ui.set_question_count(count=self.question_count)

    def start(self, count):
        parameters = {
            'amount' : count,
        }

        if self.selected_category != 0:
            parameters['category'] = self.selected_category
            print(self.selected_category)

        if self.quizz_difficulty != "any":
            parameters['difficulty'] = self.quizz_difficulty
            print(self.quizz_difficulty)

        get_response = get_request(API_QUESTIONS, parameters)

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
        print(self.question_list)

        return True

    def render_questions(self):
        question = self.question_list[0]
        answers = [n for n in html.unescape(question['incorrect_answers'])]
        answers.append(html.unescape(question['correct_answer']))
        self.ui.render_question(type=question['type'], difficulty=question['difficulty'], category=html.unescape(question['category']), question=html.unescape(question['question']), answers=answers)