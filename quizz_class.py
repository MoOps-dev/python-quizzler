from api_actions import get_request
from constants import CATEGORY_API


class Quizz:
    def __init__(self):
        self.category_list = None
        self.selected_category = 0
        self.quizz_difficulty = "Any"
        self.count = 10

    def get_categories(self):
        get_response = get_request(CATEGORY_API, {})
        self.category_list = {n['name'] : n['id'] for n in get_response["trivia_categories"]}
        self.category_list = {"Any": 0, **self.category_list}

    def set_category_id(self, value):
        self.selected_category = self.category_list[value]
        print(self.selected_category)

    def set_quizz_difficulty(self, value):
        self.quizz_difficulty = value.lower()
        print(self.quizz_difficulty)

    def start(self, count):
        self.count = count
        print(self.count)
        print("Starting quizz")