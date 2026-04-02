# trivia_api.py
import urllib.request
import json
import html
import random

def get_questions(amount=5):
    """Fetches trivia questions from the Open Trivia Database API."""
    print(f"📡 Downloading {amount} questions from the internet...")
    
    # The API URL
    url = f"https://opentdb.com/api.php?amount={amount}&type=multiple"
    
    try:
        # 1. Open the connection and read the data
        response = urllib.request.urlopen(url)
        data = json.loads(response.read())
        
        # 2. Extract and clean the data
        questions_list = []
        for item in data['results']:
            # html.unescape fixes weird symbols like &quot; or &#039;
            question_text = html.unescape(item['question'])
            correct_answer = html.unescape(item['correct_answer'])
            
            # Use a list comprehension to clean incorrect answers
            incorrect_answers = [html.unescape(ans) for ans in item['incorrect_answers']]
            
            # Combine correct and incorrect answers into one list
            all_options = incorrect_answers + [correct_answer]
            
            # Shuffle them so the correct answer isn't always last
            random.shuffle(all_options)
            
            # Pack it nicely into a dictionary
            question_dict = {
                "question": question_text,
                "options": all_options,
                "correct": correct_answer
            }
            questions_list.append(question_dict)
            
        return questions_list
        
    except Exception as e:
        print("❌ Error fetching questions! Are you connected to the internet?")
        print("Details:", e)
        return []