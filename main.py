from user import User
from user_manager import UserManager

manager = UserManager()

manager.add_user(User("Alice", "alice@example.com", "Admin"))
manager.add_user(User("Bob", "bob@example.com", "User"))

print("Список пользователей после добавления:")
manager.list_users()

manager.update_user("bob@example.com", name="Bobby")

print("\nСписок пользователей после обновления:")
manager.list_users()

manager.remove_user("alice@example.com")

print("\nСписок пользователей после удаления:")
manager.list_users()

