from api_helper import get_request
from constants import CATEGORY_API, API_QUESTIONS, CATEGORY_COUNT
from tkinter import messagebox
import html

class Quizz:
    """The main quizz brain and functionality, performs operations and request UI changes"""
    def __init__(self, **kwargs):
        self.ui = kwargs.get('ui') # the main UI passed as an argument to control UI elements

        self.question_list = None
        self.category_list = None
        self.selected_category = 0
        self.quizz_difficulty = "any"
        self.avail_count = 0
        self.score = 0
        self.question_count = 0

    def get_categories(self):
        """Makes a Get request to get the list of all available categories from opentdb.com"""
        get_response = get_request(CATEGORY_API, {}) # make a GET request
        self.category_list = {n['name'] : n['id'] for n in get_response["trivia_categories"]} # store the categories and their ids in a dictionary
        self.category_list = {"Any": 0, **self.category_list} # add a default initial value to the category dictionary

    def set_category_id(self, value):
        """Assign a value (id) to self.selected_category upon category selection"""
        if self.ui.quizz_window:
            self.ui.quizz_window.destroy() # close the quizz window if already open when you change category selection
        self.selected_category = self.category_list[value] # get the category id from the category list
        self.get_available_questions() # request the number of available questions in the category and difficulty from opentdb.com api

    def set_quizz_difficulty(self, value):
        """Assign a value (difficulty) to self.quizz_difficulty upon difficulty selection"""
        if self.ui.quizz_window:
            self.ui.quizz_window.destroy() # close the quizz window if already open when you change category selection
        self.quizz_difficulty = value.lower() # change the selected difficulty
        self.get_available_questions() # request the number of available questions in the category and difficulty from opentdb.com api

    def get_available_questions(self):
        """Makes a GET request to get the number of available questions based on the selected category and difficulty"""
        if self.selected_category != 0: # if the selected category != Any
            parameters = { # add category parameter to the api request
                'category': self.selected_category,
            }
            get_response = get_request(CATEGORY_COUNT, parameters) # make a GET request
            if self.quizz_difficulty == "any": # display the number of available question related to the selected difficulty
                self.avail_count = get_response['category_question_count']['total_question_count']
            else:
                self.avail_count = get_response['category_question_count'][f'total_{self.quizz_difficulty}_question_count']
        else:
            self.avail_count = 0 # if the selected category is 'Any', don't get the number of available questions

        self.ui.set_question_count(count=self.avail_count) # display the number of available question through the UI

    def start(self, count):
        """Starts the quizz and get questions from the opentdb.com api and store them as a current quizz list"""
        self.score = 0 # make sure score is reset
        self.question_count = 0 # make sure question counter is reset

        parameters = { # add the amount parameter to the api request
            'amount' : count,
        }

        if self.selected_category != 0: # if selected category isn't 'Any', add the category parameter to the api requesst
            parameters['category'] = self.selected_category

        if self.quizz_difficulty != "any": #if selected difficulty isn't 'Any', add the category parameter to the api requesst
            parameters['difficulty'] = self.quizz_difficulty

        get_response = get_request(API_QUESTIONS, parameters) # make a GET request to get the questions

        if get_response != "": # handle response codes from opentdb.com
            if get_response['response_code'] == 1:
                messagebox.showerror(title="Not Enough Questions", message="The selected category does not have the requested number of questions.")
                return False
            elif get_response['response_code'] == 2:
                messagebox.showerror(title="Unknown Error", message="An unknown error has occurred! Please try again later.")
                return False
            elif get_response['response_code'] == 5:
                messagebox.showerror(title="Rate Limit", message="You can only load questions every 5 seconds.")
                return False

            self.question_list = get_response['results'] # store the questions in a list
        else:
            return False

        return True # return true to open the quizz window

    def render_questions(self):
        """Sends question info to the UI and display it"""
        if len(self.question_list) > 0: # if there are questions in the question list
            self.question_count += 1 # increase the question counter
            question = self.question_list[0]
            answers = [html.unescape(n) for n in question['incorrect_answers']] # combine all the answers in one list
            answers.append(html.unescape(question['correct_answer']))
            # pass question info to the UI
            self.ui.render_question(type=question['type'], difficulty=question['difficulty'], category=html.unescape(question['category']), question=html.unescape(question['question']), answers=answers, score=self.score, q_count=self.question_count)
        else: # inform the user that there are no questions left and close the quizz window
            messagebox.showinfo(title="Questions Complete", message=f"Well Done! You have completed all the current questions, your final score is {self.score}/{self.question_count}.")
            if self.ui.quizz_window:
                self.ui.quizz_window.destroy()

    def validate_answer(self, answer):
        """Checks the answer selected by the user"""
        if len(self.question_list) > 0: # double check that there are still questions in the list
            question = self.question_list[0]
            if answer == html.unescape(question['correct_answer']): # if the selected answer is correct, increase score, give feedback and clear the question from the question list
                self.score += 1
                self.ui.correct(score=self.score, q_count=self.question_count)
                del self.question_list[0]
            else: # if the selected answer is wrong, give feedback and clear the question from the question list
                self.ui.wrong(score=self.score, q_count=self.question_count)
                del self.question_list[0]
        else:
            messagebox.showinfo(title="Questions Complete", message=f"Well Done! You have completed all the current questions, your final score is {self.score}/{self.question_count}.")
            if self.ui.quizz_window:
                self.ui.quizz_window.destroy()
