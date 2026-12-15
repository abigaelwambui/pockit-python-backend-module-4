from data.user_logic import add_user

#User class
class User:
    all_users = []
    def __init__(self, email, password):
        self.__email = email
        self.__password = password

    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, new_email):
        self.__email = new_email

    @property
    def password(self):
        return self.__password

    @password.setter
    def password(self, new_password):
        self.__password = new_password

    def save_user(self):
        new_user = {
            "email": self.__email,
            "password": self.__password
        }

        add_user(new_user)
        