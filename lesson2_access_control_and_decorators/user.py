"""
Напишите класс User, имеющий следующие свойства и методы:

- __init__(self, name, password): конструктор, принимающий имя пользователя и пароль
- name: свойство, которое возвращает имя пользователя
- password: свойство, которое позволяет установить или изменить пароль пользователя
- is_admin: свойство, которое возвращает, является ли пользователь администратором или нет
- _is_admin: свойство-помощник, которое определяет, является ли пользователь администратором или нет
- login(self, password): метод, который проверяет, соответствует ли введенный пароль паролю пользователя
- logout(self): метод, который выходит из аккаунта пользователя (устанавливает значение свойства _is_logged_in в False при условии, что пользователь залогинен)

Для свойств name и password используйте декораторы @property и @password.setter.
"""


class User:
    name: str
    _password: str
    _is_admin: bool
    _is_logged_in: bool

    def __init__(self, name, password):
        self.name = name
        self._password = password
        self._is_admin = False
        self._is_logged_in = False

    @property
    def password(self):
        return self._password

    @password.setter
    def password(self, ps):
        self._password = ps

    @property
    def is_admin(self):
        return self._is_admin

    def login(self, ps):
        if ps == self._password:
            self._is_logged_in = True
        else:
            self._is_logged_in = False

    def logout(self):
        self._is_logged_in = False




# код для проверки 
user1 = User("Alice", "qwerty")
print(user1.name)  # Alice
print(user1.password)  # qwerty
print(user1.is_admin)  # False

user1.password = "newpassword"
print(user1.password)  # newpassword

user1._is_admin = True
print(user1.is_admin)  # True

user1.login("newpassword")  # True
user1.logout()
