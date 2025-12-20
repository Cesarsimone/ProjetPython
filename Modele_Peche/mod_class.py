class Users:
    def __init__(self, id, nom, email, password):
        self.id=id
        self.nom=nom
        self.email=email
        self.password=password


    def __str__(self):
        return f'{self.id} {self.nom} {self.email} {self.password}'