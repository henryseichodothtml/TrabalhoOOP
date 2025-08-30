class User:
    def __init__(self, username:str, email:str, CPF:int, password:str):
        self.username = username
        self.email = email
        self.CPF = CPF
        self.password = password
        self.favourite_list = []
        self.watch_history = []

    def login(self, email, password):
        if self.email == email and self.password == password:
            print("Login Successful")
            return True
        print("Login Failed")
        return False
    
    def logout(self):
        return f"{self.username} has logged out."

