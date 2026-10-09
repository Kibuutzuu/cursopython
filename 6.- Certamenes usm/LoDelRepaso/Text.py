h = "[I:2:AB12]-[S:2:AB12]"


#['[I:2:AB12]', '[S:2:AB12]']
h = h.split("-")
costofinal = 0
descuento = 20/100
for i  in h:
    vehiculo = i[3]
    # print(vehiculo)
    if vehiculo == 1:
        costo = 500
    elif vehiculo == 2:
        auto = 1200
    else:
        costo = 2500
    for k in i:
        #I
        if k == "I":
            costofinal += costo
        elif k == "S":
            costofinal -= int((costofinal*20) / 100)

# print(costofinal)




n = "[I:2:AB12]"

cont = 0
inicio = 0
fin = 0
contpuntos = 1

while cont < len(n):
    caracter_actual = n[cont]
    if caracter_actual == "]":
        fin = cont

    if caracter_actual == ":" and contpuntos == 2:
        inicio = cont +1
    elif caracter_actual == ":":
        contpuntos += 1

    cont += 1
texto = n[inicio:fin]
pos = 0
stringvacio = ""
while pos < len(texto):
    if pos == len(texto) -1:
        numeronuevo = str(int(texto[-1]) + 1)
        stringvacio += numeronuevo
    else:
        stringvacio +=  texto[pos]
    pos += 1
print(stringvacio)
