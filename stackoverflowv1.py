1. Identify the actors and constraints or scope.
Users - can post answers, post questions, upvote/downvote a question or answer.

2. Make core entities.
# In StackOverflow we will have
- Users
- Answers
- Questions
- Votes
- Comments

Define interaction of these entities.
- User have - answer, question.
- Answer have comments and votes.
- Question have answers and votes.

3. Define classes and interfaces.

User
- name, creation date, contact info, list of answers, list of questions, reputation.

Question
- id, title, content, creation date, tags, list of answers, posted by user

Answers
- Question id, content, votes, posted by user, votes.

Comments
- content, related to answer or question, user.

post answer
get answer

post question
get question
get votes

Define a central manager class
- StackOverflow

from enum import Enum
from abc import ABC, abstractmethod

class Reputation(Enum):
    Noob = ("Noob", 0)
    Begineer = (10
    Medium = 100
    Best = 500
                
    def __init__(self, label, level):
        self.label = label
        self.level = level

                
class Votable(ABC):
    def __init__(self):
        self.upvote = 0
        self.downvote = 0
        
    @abstractmethod
    def upvote(self):
        pass
    
    @abstractmethod
    def downvote(self):
        pass
        
                
class User:
    def __init__(self, name, ):
        self.name = name
        self.creation_date = Date.now()
        self.contact_info = contact_info
        self.reputation = Votes
        ...
        

                
class Commentable(ABC):
    def __init__(self):
        pass
    
    @abstractmethod
    def comment(self, content):
        pass
    
    @abstractmethod
    def get_comment(self, user, question):
        pass

                
                
class Answer(Votable, Commentable):
    def __init__(self, content, user_id, question_id):
        self.content = content
        self.user_id = user_id
        self.question_id = question_id
        self.votes = Vote()
        self.creation_date = Date.now()
    
    def comment(self, comment):
        self.comment = comment
        self.comment.creation_date = Date.now()
    
    def get_comment(self):
        return self.comment

    def upvote(self):
        self.votes.upvoate +=1
    
    def downvote(self):
        self.votes.downvotes += 1
    
                
class Question(Votable, Commentable):
    
    def __init__(self, title, body, user_id):
        self.title = title
        self.body = body
        self.user_id = user_id
        self.question_id = question_id
        self.votes = Vote()
        self.creation_date = Date.now()
    
    def comment(self, comment):
        self.comment = comment
        self.comment.creation_date = Date.now()
    
    def get_comment(self):
        return self.comment

    def upvote(self):
        self.votes.upvoate +=1
    
    def downvote(self):
        self.votes.downvotes += 1
                
                
def StackOverflow:
    def __init__(self):
        self.answers: dict[int, Answer] = {}
        self.questions = dict[int, List[Question]] = {}
        self.question_to_answer_map: dict[int, List[int]] = {}
        self.users = dict[int, User] = {}
    
    def create_user(self, user_obj):
        # Find and add, if already found skip it.
        self.users.append(user_obj)
    
    def answer_question(self, question_id: int, answer_content: str, user: User):
        if question_id not in self.question:
            raise ValueError("Incorrect question asked")
        if question_id not in self.user[user.id]:
            raise ValueError("Incorrect user")
        ans = Answer(answer_content, user, question_id)
        self.answer[ans.id] = ans
        self.question_to_answer_map[question_id].append(ans.id)
                
                
    def ask_question(self, id: int, user: User, title: str, body: str):
        if id in self.questions:
            raise "Question is already asked"
        if not title.strip():
            raise ValueError("Question has not title")
        if not body or body.strip():
            raise ValueError("Question has no body")
        
        tags = [Tag(name) for name in tag_names]
        question = Question(user, title, body)
        # Store the actual question in the question map
        # Then store this question id in the user array for that user.
        self.questions[question.id] = question
        self.users[user.id].append(question.id)
    
    def upvote(self, user, question_id):
        q = self.question[question_id]
        q.vote.upvote()
        self.question[question_id] = q
    
    def downvote(self, question_id):
        # Same as above just call downvote
        pass

                
"""
    Chatgpt solution.
"""

                
from abc import ABC, abstractmethod
from datetime import datetime


# -----------------------------
# Base Interfaces
# -----------------------------

class Commentable(ABC):

    @abstractmethod
    def add_comment(self, comment):
        pass

    @abstractmethod
    def get_comments(self):
        pass


class Votable(ABC):

    @abstractmethod
    def upvote(self, user_id):
        pass

    @abstractmethod
    def downvote(self, user_id):
        pass


# -----------------------------
# Core Entities
# -----------------------------

class Vote:

    def __init__(self, user_id, is_upvote):
        self.user_id = user_id
        self.is_upvote = is_upvote
        self.creation_date = datetime.now()


class Comment:

    def __init__(self, comment_id, content, user_id):
        self.id = comment_id
        self.content = content
        self.user_id = user_id
        self.creation_date = datetime.now()


class User:

    def __init__(self, user_id, name, contact_info):
        self.id = user_id
        self.name = name
        self.contact_info = contact_info
        self.creation_date = datetime.now()

        self.reputation = 0

        self.question_ids = []
        self.answer_ids = []


class Answer(Commentable, Votable):

    def __init__(self, answer_id, question_id, user_id, content):
        self.id = answer_id
        self.question_id = question_id
        self.user_id = user_id
        self.content = content
        self.creation_date = datetime.now()

        self.comments = []
        self.votes = {}

    def add_comment(self, comment):
        self.comments.append(comment)

    def get_comments(self):
        return self.comments

    def upvote(self, user_id):
        self.votes[user_id] = Vote(user_id, True)

    def downvote(self, user_id):
        self.votes[user_id] = Vote(user_id, False)

    def score(self):
        score = 0
        for vote in self.votes.values():
            score += 1 if vote.is_upvote else -1
        return score


class Question(Commentable, Votable):

    def __init__(self, question_id, title, body, user_id, tags):
        self.id = question_id
        self.title = title
        self.body = body
        self.user_id = user_id
        self.tags = tags
        self.creation_date = datetime.now()

        self.answers = []
        self.comments = []
        self.votes = {}

    def add_answer(self, answer):
        self.answers.append(answer)

    def add_comment(self, comment):
        self.comments.append(comment)

    def get_comments(self):
        return self.comments

    def upvote(self, user_id):
        self.votes[user_id] = Vote(user_id, True)

    def downvote(self, user_id):
        self.votes[user_id] = Vote(user_id, False)

    def score(self):
        score = 0
        for vote in self.votes.values():
            score += 1 if vote.is_upvote else -1
        return score


# -----------------------------
# Manager
# -----------------------------

class StackOverflow:

    def __init__(self):
        self.users = {}
        self.questions = {}
        self.answers = {}

    def create_user(self, user):
        if user.id in self.users:
            raise ValueError("User already exists")

        self.users[user.id] = user

    def ask_question(self, question):

        if question.id in self.questions:
            raise ValueError("Question already exists")

        self.questions[question.id] = question
        self.users[question.user_id].question_ids.append(question.id)

    def answer_question(self, answer):

        if answer.question_id not in self.questions:
            raise ValueError("Question does not exist")

        self.answers[answer.id] = answer

        self.questions[answer.question_id].add_answer(answer)
        self.users[answer.user_id].answer_ids.append(answer.id)

    def upvote_question(self, question_id, user_id):
        self.questions[question_id].upvote(user_id)

    def downvote_question(self, question_id, user_id):
        self.questions[question_id].downvote(user_id)

    def upvote_answer(self, answer_id, user_id):
        self.answers[answer_id].upvote(user_id)

    def downvote_answer(self, answer_id, user_id):
        self.answers[answer_id].downvote(user_id)

    def add_comment_to_question(self, question_id, comment):
        self.questions[question_id].add_comment(comment)

    def add_comment_to_answer(self, answer_id, comment):
        self.answers[answer_id].add_comment(comment)
