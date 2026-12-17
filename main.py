import random
from answer import AnswerClass
from question import QuestionClass

first = AnswerClass("uga buga",False,"buga uga")
second = AnswerClass("right Answer", True, "right Answer")

third = AnswerClass("67",True,"six Seven")
fourth = AnswerClass("tro lolo",False,"lololo")

fifth = AnswerClass("bluh bleh",False,"bleh bluh")
sixth = AnswerClass("MAOE",True,"Silvin")

seventh = AnswerClass("AI BONORO",True,"Gozar")
eight = AnswerClass("AI LULINHA",False,"Cartucho de carabina")

list_of_answers = [first,second]
list_of_answers2 = [third,fourth]
list_of_answers3 = [fifth,sixth]
list_of_answers4 = [eight,seventh]

question_class = QuestionClass("which one is the right answer",list_of_answers)
question_class2 = QuestionClass("Which right answer is the one", list_of_answers2)
question_class3 = QuestionClass("Which answer right  is the one", list_of_answers3)
question_class4 = QuestionClass("Right answer which is the one", list_of_answers4)

Possible_questions = [question_class,question_class2,question_class3,question_class4]
print("how many questions you wish to answer?")

while True:

    try:
        sample = int(input())
        if sample < 1:
            print("At least 1 please")
            continue
        used_questions = random.sample(Possible_questions,sample)
        break

    except ValueError:
        print("is this a joke to you >:(")

corrects = 0
incorrect = 0

for questions in used_questions:
    questions.shuffle_answers()
    questions.show_question()

    print(f"Which is the correct answer? (answer using a number between 1 and {len(questions.answers)})")
    while True:
        try:
            user_answer = int(input())
            if user_answer < 1:
                print(f"please input a number between 1 and {len(questions.answers)}")
                continue
            selected_answer = questions.answers[user_answer - 1]
            result = selected_answer.check_answer()
            if result:
                print("you answered correctly")
                corrects += 1
                break
            else:
                print("you answered incorrectly")
                incorrect += 1
                selected_answer.show_justification()
                break
        except IndexError:
            print(f"please input a number between 1 and {len(questions.answers)}")
        except ValueError:
            print("is this a joke to you >:(")

print(f"\nYou have finished the trial\n"
    f"Total questions: {sample}\n"
    f"Correct answers: {corrects}\n"
    f"Incorrect answers: {incorrect}\n"
    f"Final Score:{(corrects/sample)*100:.2f}%"
    )