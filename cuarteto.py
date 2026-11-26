def infijo_a_postfijo(expresion):
    precedencia={"+":1,"-":1,"*":2,"/":2,"^":3}
    pila=[]
    salida=[]
    tokens =expresion.replace(" ","")
    for token in tokens:
        if token.isalnum():
            salida.append(token)
        elif token=="(":
            pila.append(token)
        elif token==")":
            while pila and pila[-1] !="(":
                salida.append(pila.pop())
            if pila:
                pila.pop()
        else:
            while pila and pila[-1]!="(":
                cima=pila[-1]
                if precedencia[cima]>precedencia[token] and token!="^":
                    salida.append(pila.pop())
                elif precedencia[cima]==precedencia[token] and token!="^":
                    salida.append(pila.pop())
                else:
                    break
            pila.append(token)
    while pila:
        salida.append(pila.pop())
    return salida
def generar(postfija) :
    pila=[]
    cuadruplos=[]
    contador =1
    operadores=["+","-","*","/","^"]
    for token in postfija:
        if token not in operadores:
            pila.append(token)
        else:
            b=pila.pop()
            a=pila.pop()
            temporal ="T"+str(contador)
            contador+=1
            pila.append(temporal)
            cuadruplos.append([token,a,b,temporal])
    return cuadruplos
ejemplo = "A + B* C ^ D - E"
print(generar(infijo_a_postfijo(ejemplo)))