from Catalog import Catalog

class Admin:
    def __init__ (self, id:int, password:str):
        self.id = int(id)
        self.password = str(password)

    def login(self, id, password):
        if self.id == id and self.password == password:
            print("Login Successful")
            return True
        print("Login Failed")
        return False

    def logout(self):
        return "logged out."

    def add_midia(self, midia):
        Catalog.catalog.append(midia)
        return f"Mídia '{midia.title}' added!"

    def remove_midia(self, midia):
        if midia in Catalog.catalog:
            Catalog.catalog.remove(midia)
            return f"Midia '{midia.title}' removed!"
        return "Midia not found."