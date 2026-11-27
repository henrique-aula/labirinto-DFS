class Jogo:
    adjacentes = [(0, 1), (0, -1), (1, 0), (-1, 0)]

    def __init__(self, px, py, char, mapa):
        self.px = px
        self.py = py
        self.char = char
        self.mapa_string = mapa
        self.carregar_mapa()

    def carregar_mapa(self):
        with open(self.mapa_string ,"r") as file:
            try:
                labirinto_string = file.read()
                labirinto_string = labirinto_string.replace("\r", "")
                linhas = labirinto_string.split("\n")
                self.altura = len(linhas)-1
                self.comprimento = len(linhas[0])
                self.mapa = list(labirinto_string)
            except:
                exit()

        self.golx = self.comprimento-1
        self.goly = self.altura-1
        self.put_at_coords(self.golx, self.goly, "G")

        self.put_player()
        # print(''.join(self.mapa), self.comprimento, self.altura)
        self.resolver()


    def get_coords_index(self, x, y):
        return (y*(self.comprimento+1) + x)

    def put_at_coords(self, x, y, char):
        index = (y*(self.comprimento+1) + x)
        try:
            self.mapa[index] = char
        except:
            pass

    def put_player(self):
        index = (self.py*(self.comprimento+1) + self.px)

        if (self.mapa[index] != " "):
            return

        try:
            pos = self.mapa.index("O")
            self.mapa[pos] = " "
        except:
            pass

        try:
            self.mapa[index] = self.char
        except:
            pass
    
        return

    def get_vizinhos(self, x, y):
        lista = []
        
        for coords in self.adjacentes:
            index = self.get_coords_index(x + coords[0], y + coords[1])
            if (index < 0 or index >= len(self.mapa)):
                continue
            if (self.mapa[index] not in {" ", "G"}):
                continue
            lista.append((x + coords[0], y + coords[1]))

        return lista

    def resolver(self):
        solucao = {}
        fila = []

        index = self.get_coords_index(self.px, self.py)
        atual_x = self.px
        atual_y = self.py
        encontrou = True

        while self.mapa[index] != "G":
            prox = self.get_vizinhos(atual_x, atual_y)
            for p in prox:
                if p not in solucao:
                    solucao[p] = (atual_x, atual_y)
                    fila.append(p)

            if len(fila) <= 0:
                encontrou = False
                break

            prox = fila[0]
            fila = fila[1:]

            index = self.get_coords_index(prox[0], prox[1])
            atual_x = prox[0]
            atual_y = prox[1]


        while encontrou:
            if (atual_x, atual_y) not in solucao:
                break
            
            prox = solucao[(atual_x, atual_y)]
            self.put_at_coords(prox[0], prox[1], "#")
            atual_x = prox[0]
            atual_y = prox[1]


        with open("resposta.txt", "w") as file:
            file.write("".join(self.mapa))


        return

jogo = Jogo(0, 1, "O", "mapa.txt")