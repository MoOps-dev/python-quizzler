# Quizzler: A Python Quiz App

**Quizzler** is a Python-based application that allows users to play interactive trivia quizzes. The app fetches quiz questions from the **Open Trivia Database (OPENTDB)**, a free API that provides a wide range of trivia questions across various categories, difficulty levels, and formats (e.g., multiple choice, true/false).

---

## Python Concepts and Practices Used

1. **Tkinter Library (GUI Development)**  
   The app uses the Tkinter library to create a graphical user interface (GUI), allowing users to interact with the quiz through buttons, labels, and dialog boxes.

2. **Object-Oriented Programming (OOP)**  
   The app is structured around classes and objects, promoting modular, readable, and maintainable code.

3. **Core Data Structures**  
   Extensive use of **lists**, **dictionaries**, and **loops** to store questions, answers, and handle game logic efficiently.

4. **List and Dictionary Comprehension**  
   Compact and Pythonic data transformation for cleaner, more efficient code:
   ``` python
    self.category_list = {n['name']: n['id'] for n in get_response["trivia_categories"]}
   ```
5. **GET Requests Using the requests Library**  
    The app sends HTTP GET requests to the Open Trivia Database API to retrieve trivia questions dynamically.

6. **Exception and Response Code Handling**  
    Proper error handling ensures smooth user experience even during connection issues or API limits:

    ```` python
    def get_request(api, parameters):
        """Makes a GET request and returns the response"""
        try:
            response = requests.get(api, params=parameters)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 429:
                messagebox.showwarning(title="Bad Request", message="You are making too many requests, please wait a moment then try again.")
                return ""
        except requests.exceptions.ConnectionError:
            messagebox.showwarning(title="Failed to connect", message="Failed to connect to the targeted API, please check your internet connection or try again later.")
            return ""
    ````

## Key Features:
1. **Fetch Quiz Questions:**  
   Quizzler interacts with the Open Trivia Database API to pull trivia questions based on the user's selected category, difficulty level, and question type.
   
2. **Dynamic User Interface:**  
   The app presents a simple and interactive command-line or GUI interface (depending on the implementation), where users can choose their quiz parameters and see questions along with possible answers.

3. **Scoring System:**  
   Users receive feedback on their answers, and the app keeps track of the score as they progress through the quiz.

4. **Customizable Quiz Settings:**  
   Users can select the difficulty level (easy, medium, hard), the type of questions (multiple choice, true/false), and the category (e.g., General Knowledge, Entertainment, Science).

5. **API Integration:**  
   The app integrates with the Open Trivia Database API to ensure that it can pull the most recent questions and offer a variety of quiz topics.

6. **Interactive Experience:**  
   Users answer questions in real-time, and the app provides immediate feedback on whether the answer is correct or incorrect, along with the correct answer for reference.

## How It Works:
1. **User Input:**  
   The user is prompted to select the quiz category, difficulty, and type of question.
   
2. **API Request:**  
   Quizzler makes a request to the Open Trivia Database API with the user's parameters, retrieving a set of questions.

3. **Display Questions:**  
   The questions are displayed one at a time with multiple-choice answers or true/false options.
   
4. **User Response:**  
   The user selects or enters their answer, and Quizzler immediately shows whether it was correct, updating the score.

5. **End of Quiz:**  
   At the end of the quiz, the final score is displayed, and the user can choose to play again with new settings.

## Conclusion:
Quizzler is an engaging and interactive way to test your trivia knowledge using Python and the Open Trivia Database. It provides a customizable quiz experience with real-time feedback, making it a fun app for trivia enthusiasts.

## App Preview:
![Python Quizzler](https://media0.giphy.com/media/v1.Y2lkPTc5MGI3NjExOWplNzRhYW94dDJjMmt3ODZ4bzlxNDhkbW0wbWJzNWpwOThoOGIwbiZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/1kdumsj3RLfnM7ATMH/giphy.gif)

![Python Quizzler](https://media2.giphy.com/media/v1.Y2lkPTc5MGI3NjExNHg2aHVia3JzMW9naHBsc25wY3BqaXo1OGp3NWw3M3Eza2M1c3E0dSZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/gf3vlIspRWijGNXhyE/giphy.gif)