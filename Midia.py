class Midia:
    def __init__(self, title: str, description: str, genre: str, release_date: str, classification: int, duration: int):
        self.title = title
        self.description = description
        self.genre = genre
        self.release_date = release_date
        self.classification = classification
        self.duration = duration

    def play(self, user):

        return("Playing")

    def pause(self, user):

        return("Pausing")

    def stop(self, user):

        return("Stopping")

    def favourite(self, user):
        if self not in user.favourite_list:
            user.favourite_list.append(self)
            print(f"{user.username} favourited {self}")
        else:
            user.favourite_list.remove(self)
            print(f"{self.title} removido dos favoritos de {user.username}.")