class User:
    def __init__(self, name, email, role):
        self.name = name
        self.email = email
        self.role = role

    def __str__(self):
        return f"{self.name} ({self.email}) - {self.role}"