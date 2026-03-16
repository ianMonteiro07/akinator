import collections


class Node:
    def __init__(self, question=None, answer=None):
        self.question = question 
        self.answer = answer     
        self.yes = None          
        self.no = None           

def build_tree():
    
    root = Node(question="Vive na água?")
    
    
    root.yes = Node(question="É mamífero?")
    root.no = Node(question="Tem asas?")
    
    
    root.yes.yes = Node(answer="Golfinho")
    root.yes.no = Node(answer="Tubarão")
    
    root.no.yes = Node(answer="Águia")
    root.no.no = Node(answer="Cachorro")
    
    return root