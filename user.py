class BaseUser:
    def __init__(self, id, username, password_hash, role="Staff"):
        self.id = id
        self.username = username
        self.passwordHash = password_hash
        self.role = role
        
    def login(self): 
        return True

class AdminUser(BaseUser):
    def __init__(self, id, username, password_hash):
        super().__init__(id, username, password_hash, "Admin")

# CREATIONAL 2: FACTORY METHOD
class UserFactory:
    @staticmethod
    def create_user(user_id, username, password_hash, role):
        if role == "Admin":
            return AdminUser(user_id, username, password_hash)
        return BaseUser(user_id, username, password_hash, role)