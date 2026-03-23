class VisitaServicio:
    def __init__(self):
        self.__visitantes = []

    def registrar(self, visitante):
        for v in self.__visitantes:
            if v.cedula == visitante.cedula:
                return False
        self.__visitantes.append(visitante)
        return True

    def listar(self):
        return self.__visitantes

    def eliminar(self, cedula):
        for v in self.__visitantes:
            if v.cedula == cedula:
                self.__visitantes.remove(v)
                return True
        return False