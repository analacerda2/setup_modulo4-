# classe base
class Animal:
    def falar(self):
        print("som generico")

# classe filha cachorro


class cachorro(Animal):
    def falar(self):
        print("au au")

 # classe filha gato


class Gato(Animal):
    def falar(self):
        print("Miau")

# código principal


if __name__ == "__main__":

    cachorro = cachorro()
    Gato = Gato()

    cachorro.falar()     # saida "au, au"
    Gato.falar()
