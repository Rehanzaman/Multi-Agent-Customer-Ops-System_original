class Memory:
    def __init__(self):
        self.db = {}

    def get(self, user_id):
        return self.db.get(user_id, [])

    def save(self, user_id, message):
        if user_id not in self.db:
            self.db[user_id] = []
        self.db[user_id].append(message)