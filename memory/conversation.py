from collections import deque


class ConversationMemory:

    def __init__(self, max_history=10):
        self.history = deque(maxlen=max_history)

    def add_message(self, role, content):
        self.history.append({
            "role": role,
            "content": content
        })

    def get_messages(self):
        return list(self.history)

    def clear(self):
        self.history.clear()

    def last_message(self):
        if len(self.history) == 0:
            return None
        return self.history[-1]

    def size(self):
        return len(self.history)