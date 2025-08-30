from Midia import Midia
from User import User
from Admin import Admin
from Catalog import Catalog

u1 = User("devHenrySeicho", "henryseicho@email.com", 12345678900, "senha")
u1.login("henryseicho@email.com", "senha")

adm1 = Admin(12345, "senha")
adm1.login(12345, "senha")

midia1 = Midia("Fast&Furious", "Strong bald guys speeding up", "action", "10/01/2003", 18, 120)
midia2 = Midia("Teste", "abc...", "comedy", "01/01/2000", 10, 130)

print(adm1.add_midia(midia1))
print(adm1.add_midia(midia2))

for midia in Catalog.catalog:
    print(midia.title, midia.genre, midia.classification)

midia1.favourite(u1)

for midia in u1.favourite_list:
    print(midia.title, midia.genre, midia.classification)