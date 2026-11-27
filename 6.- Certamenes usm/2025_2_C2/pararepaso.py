from vinos_diccionario import tipo_cepa

def mayor_produccion(nom_arch, tipo_cepa, filtro_tipo):
    miau = open(nom_arch, 'r', encoding='utf-8')
    vinosdict = {}
    for linea in miau:
        linea = linea.strip().split(',')
        region = linea[0]
        subregion = linea[1]
        vino = linea[2]
        hectareas = linea[3]
        ton_hect = linea[4]

        if tipo_cepa[vino] == filtro_tipo:
            if vino not in vinosdict:
                vinosdict[vino] = 0
            vinosdict[vino] += float(hectareas) * float(ton_hect)
    miau.close()


    ordenados = []
    for orden in vinosdict:
        ordenados.append([vinosdict[orden], orden])
    ordenados.sort()
    ordenados.reverse()


    cepas_final = []
    for i in ordenados:
        cepas_final.append(i[1])

    return cepas_final[:3]



def cepas_por_subregion(nom_arch, filtro_region, n):
    miau = open(nom_arch, 'r', encoding='utf-8')
    subregs = {}
    for linea in miau:
        linea = linea.strip().split(',')
        region = linea[0]
        subregion = linea[1]
        vino = linea[2]
        hectareas = int(linea[3])
        ton_hect = linea[4]

        if region == filtro_region:
            if subregion not in subregs:
                subregs[subregion] = []
            subregs[subregion].append([hectareas, vino])
    miau.close()


    for i in subregs:
        subregs[i].sort()
        subregs[i].reverse()


    creados = []
    for subregion in subregs:
        creados.append(subregion)
        guau = open(subregion + '.txt', 'w', encoding='utf-8')
        guau.write(f"Las {n} mayores plantaciones en {subregion} ({filtro_region}): \n")

        contador = 0

        for hectareasvino in subregs[subregion]:
            if contador < n:
                guau.write(f"\t {contador+1}.- {hectareasvino[0]} hectareas de {hectareasvino[1]}\n")
                contador += 1

        guau.close()

    return creados

print(cepas_por_subregion('vinos_chile.csv', 'Maule', 4))