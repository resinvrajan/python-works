# define a calculater with add method takes any number of parametr

class Calculer:
    def add(self,*num):
        print(sum(num))
calculater=Calculer()
calculater.add(1,2,7)

