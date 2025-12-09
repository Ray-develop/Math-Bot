# Saludar
saludar = "Hola, em dic MathBot"
print(saludar)
# Preguntar el Nom
nom = input("Com et dius? ")
nom = nom.split(" ")
nom = nom[-1]
print("Hola" + " " + nom + "," + " " + "encantat de conèixer" + 3*"!")
# Preguntes 
p0 = "Vols ajuda? "
p1 = "T'agraden les mates? "
p2 = "Quin curs fas? "
p3 = "Quina branca de les mates t'agrada més? "
p4 = "Quin tema vols practicar avui? "
p5 = "Tens algun dubte?(Si/No) "
#resposta 0
exit_early = False
while True:
    resposta_p0 = input(p0)
    if any(paraula in resposta_p0.lower() for paraula in ["si","potser"]):
        print("M'alegro que vulguis la meva ajuda")
        break
    elif any(paraula in resposta_p0.lower() for paraula in ["no","potser que no"]):
        exit_early = True
        break
    else:
        print("No he entès bé. Pots tornar-ho a dir?")
if exit_early:
    print("Molt bé, si tens algun dubte ja saps on trobar-me")
    raise SystemExit
#resposta 1
while True:
    resposta_p1 = input(p1)
    if any(paraula in resposta_p1.lower() for paraula in ["no","gaire"]):
        print("Espero que després d'aquesta conversa t'agradin")
        break
    elif any(paraula in resposta_p1.lower() for paraula in ["si","molt"]):
        print("Si es aixi, t'anirà bé!")
        break
    else:
        print("No he entès bé. Pots tornar-ho a dir?")

#resposta 2
paraules_clau_prim = ["primaria","Primaria"]
paraules_clau_eso = ["eso","institut"]
paraules_clau_batxillerat = ["batxillerat","batxi","btx"]
paraules_clau_universitat = ["universitat","uni"]
while True:
    resposta_p2 = input(p2)  
    if any(paraula in resposta_p2.lower() for paraula in paraules_clau_prim):
        print("Donc començarem desde el nivell més baix")
        break
    elif any(paraula in resposta_p2.lower() for paraula in paraules_clau_eso):
        print("Perfecte, en aquesta etapa ja hauries de tenir un coneixement més avançat")
        break
    elif any(paraula in resposta_p2.lower() for paraula in paraules_clau_batxillerat):
        print("Genial, en aquesta etapa ja hauries de ser tot un expert en mates")
        break
    elif any(paraula in resposta_p2.lower() for paraula in paraules_clau_universitat):
        print("No arribo a un un nivell tan alt, pero fare el possible per ajudar-te")
        break
    else:
        print("No he entès bé. Pots tornar-ho a dir?")
#resposta 3

while True:
    resposta_p3 = input(p3)
    if any(paraula in resposta_p3.lower() for paraula in ["números","operacions amb enters","operacions amb decimals","operacions amb fraccions"]):
        print("Aquesta es la base de les mates, molt bé!")
        break
    elif any(paraula in resposta_p3.lower() for paraula in ["geometria","cacul","estadistica"]):
        print("Perfecte, aquesta és una de les branques més interessants y importants de les mates")
        break
    elif any(paraula in resposta_p3.lower() for paraula in ["algebra"]):
        print("Genial, aquesta es la que més m'agrada ja que per mi és la més divertida i pot arribar a ser la més complexa")
        break
    else:
        print("No he entès bé. Pots tornar-ho a dir?")


#resposta 4

while True:
    resposta_p4 = input(p4)
   
    if any(paraula in resposta_p4.lower() for paraula in ["sumes", "restes", "multiplicacions", "divisions"]):
        print("D'acord, practicarem operacions bàsiques!")
        break
    elif any(paraula in resposta_p4.lower() for paraula in ["equacions", "funcions"]):
        print("Perfecte, treballarem amb algebra!")
        break
    elif any(paraula in resposta_p4.lower() for paraula in ["angles", "triangles", "cercles"]):
        print("Genial, farem geometria!")
        break
    elif any(paraula in resposta_p4.lower() for paraula in ["pitagores", "pitagòres"]):
        print("D'acord, treballarem amb pitàgores.")
        break
    elif any(paraula in resposta_p4.lower() for paraula in ["polinomis", "polinomios"]):
        print("Excelent, practicarem una mica amb els polinomis")
        break
    else:
        print("No he entès bé. Pots tornar-ho a dir?")

#resposta 5
while True:
    resposta_p5 = input(p5)
    if any(paraula in resposta_p5.lower() for paraula in ["si","potser"]):
        print("Endavant, pregunta'm el que vulguis")
        break
    elif any(paraula in resposta_p5.lower() for paraula in ["no","potser que no","ara no","ara mateix no","no ho crec"]):
        print("Molt bé, si tens algun dubte ja saps on trobar-me")
        if exit_early:
            print("Molt bé, si tens algun dubte ja saps on trobar-me")
            raise SystemExit
    else:
        print("No he entès bé. Pots tornar-ho a dir?")

#pregunta 1
while True:
    r1 = input("Dubte: ")
    if any(paraula in r1.lower() for paraula in ["sumes", "restes", "multiplicacions", "divisions"]):
        print("Molt be, ara t'ho explico")
        print("Les operacions basiques son les següents: Suma, Resta, Multiplicació i Divisió")
        print("La suma és quan ajuntes dos o més nombres per obtenir-ne un de nou, la resta és quan treus una quantitat d'una altre, la multiplicació es una suma repetida i la divisió és quan reparteixes una quantitat en parts iguals")
        break
    elif any(paraula in r1.lower() for paraula in ["equacions", "funcions"]):
        print("Molt be, ara t'ho explico")
        print("L'àlgebra es una branca de les matemàtiques que estudia les relacions i operacions entre nombres i altres entitats matemàtiques mitjançant l'ús de símbols i lletres")
        print("Les equacions son igualtats que contenen una o mes incognites representades per lletres, i les funcions son relacions entre dos conjunts de nombres on a cada element del primer conjunt li correspon un element del segon conjunt")
        break
    elif any(paraula in r1.lower() for paraula in ["angles", "triangles", "cercles","angle", "triangle", "cercle"]):
        print("Molt be, ara t'ho explico")
        print("La geometria es una branca de les matemàtiques que estudia les propietats i les relacions dels punts, les línies, les superfícies i els cossos en l'espai")
        print("Els angles son la mesura de la inclinació entre dues línies que es tallen en un punt, els triangles son figures planes amb tres costats i tres angles, i els cercles son figures planes on tots els punts estan a la mateixa distància del centre")
        break
    elif any(paraula in r1.lower() for paraula in ["pitagores"]):
        print("Molt be, ara t'ho explico")
        print("El teorema de Pitàgores estableix que en un triangle rectangle, el quadrat de la longitud de la hipotenusa (el costat oposat a l'angle recte) es igual a la suma dels quadrats de les longituds dels altres dos costats")
        print("Això es pot expressar matemàticament com: c² = a² + b², on c representa la longitud de la hipotenusa i a i b representen les longituds dels altres dos costats")
        break
    elif any(paraula in r1.lower() for paraula in ["polinomis","binomis"]):
         print("El polinomi és una expressió algebraica formada per la suma de diversos monomis o termes, cadascun dels quals és el producte d'un coeficient constant i de valor conegut. Una o diverses variables o indeterminades, no necessàriament diferents entre si (denotades generalment com a x, y,...,  anomenades així perquè el seu valor no està prefixat per endavant.A àlgebra, un binomi consta únicamente d'una suma o resta de dos monomis.")
         break
    else:
     	print("No he entès bé. Pots tornar-ho a dir?")
#pregunta 2

while True:
    r2 = input("Tens algun altre dubte?(Si/No) ")
    if any(paraula in r2.lower() for paraula in ["si","crec que si"]):
        print("Endavant, pregunta'm el que vulguis")
        r2_5 = input("Dubte: ")
        if any(paraula in r2_5.lower() for paraula in ["sumes", "restes", "multiplicacions", "divisions"]):
            print("Molt be, ara t'ho explico")
            print("Les operacions basiques son les següents: Suma, Resta, Multiplicació i Divisió")
            print("La suma és quan ajuntes dos o més nombres per obtenir-ne un de nou, la resta és quan treus una quantitat d'una altre, la multiplicació es una suma repetida i la divisió és quan reparteixes una quantitat en parts iguals")
            
        elif any(paraula in r2_5.lower() for paraula in ["equacions", "funcions"]):
            print("Molt be, ara t'ho explico")
            print("L'àlgebra es una branca de les matemàtiques que estudia les relacions i operacions entre nombres i altres entitats matemàtiques mitjançant l'ús de símbols i lletres")
            print("Les equacions son igualtats que contenen una o mes incognites representades per lletres, i les funcions son relacions entre dos conjunts de nombres on a cada element del primer conjunt li correspon un element del segon conjunt")
            
        elif any(paraula in r2_5.lower() for paraula in ["angles", "triangles", "cercles"]):
            print("Molt be, ara t'ho explico")
            print("La geometria es una branca de les matemàtiques que estudia les propietats i les relacions dels punts, les línies, les superfícies i els cossos en l'espai")
            print("Els angles son la mesura de la inclinació entre dues línies que es tallen en un punt, els triangles son figures planes amb tres costats i tres angles, i els cercles son figures planes on tots els punts estan a la mateixa distància del centre")
            
        elif any(paraula in r2_5.lower() for paraula in ["pitagores"]):
            print("Molt be, ara t'ho explico")
            print("El teorema de Pitàgores estableix que en un triangle rectangle, el quadrat de la longitud de la hipotenusa (el costat oposat a l'angle recte) es igual a la suma dels quadrats de les longituds dels altres dos costats")
            print("Això es pot expressar matemàticament com: c² = a² + b², on c representa la longitud de la hipotenusa i a i b representen les longituds dels altres dos costats")
        
        elif any(paraula in r1.lower() for paraula in ["polinomis","binomis"]):
            print("Molt be, ara t'ho explico")
            print("El polinomi és una expressió algebraica formada per la suma de diversos monomis o termes, cadascun dels quals és el producte d'un coeficient constant i de valor conegut. Una o diverses variables o indeterminades, no necessàriament diferents entre si (denotades generalment com a x, y,...,  anomenades així perquè el seu valor no està prefixat per endavant.A àlgebra, un binomi consta únicamente d'una suma o resta de dos monomis.")

    elif any(paraula in r2.lower() for paraula in ["no","crec que no","ara no","ara mateix no","no ho crec"]):
        print("Molt bé, si tens algun dubte ja saps on trobar-me")
        break
    else:
        print("No he entès bé. Pots tornar-ho a dir?")

print('Fins un altre' + ' ' + nom + '!!!')



Codi_previ_final.py s'està mostrant.
