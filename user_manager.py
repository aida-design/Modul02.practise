class UserManager:
    def __init__(self):
        self.users = []

    def add_user(self, user):
        self.users.append(user)

    def remove_user(self, email):
        self.users = [user for user in self.users if user.email != email]

    def update_user(self, email, name=None, role=None):
        for user in self.users:
            if user.email == email:
                if name:
                    user.name = name
                if role:
                    user.role = role

    def list_users(self):
        for user in self.users:
            print(user)
