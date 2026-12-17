class AnswerClass:
    def __init__(self, text:str, is_correct:bool, justification:str):
        self.text = text
        self.is_correct = is_correct
        self.justification = justification

    def show_text(self):
        print(self.text)
    def check_answer(self):
        return self.is_correct
    def show_justification(self):
        print(self.justification)

