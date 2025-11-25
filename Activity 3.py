class India():
    def capital(self):
        print("New Delhi is the capital of India.")
    def language(self):
        print("Hindi is the most widely spoken language of india")
    def type(self):
        print("Developing")
class Usa():
    def capital(self):
        print("Washington DC")
    def language(self):
        print("English")
    def type(self):
        print("Developed")
obj_ind = India()
obj_usa = Usa()
for country in (obj_ind, obj_usa):
    country.capital()
    country.language()
    country.type()
    