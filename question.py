from answer import AnswerClass
import random

class QuestionClass:
    def __init__(self, question:str,answers:list[AnswerClass]):
        self.question = question
        self.answers = answers

    def show_question(self):
        print(self.question)

        for x, answer in enumerate(self.answers, start=1):
            print(f"{x}.", end=" ")
            answer.show_text()

    def shuffle_answers(self):
        random.shuffle(self.answers)