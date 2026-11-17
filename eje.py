cadena =input()
token=[]
palabra=""
valido=True
for c in cadena:
    if c=="":
        if palabra !="":
            token.append(palabra)
            palabra=""
    elif c=="(" or c==")":
        if palabra!= "":
            token.append(palabre)
            palabra=""
    else:
        palabra+=c
if palabra!="":
    token.append(palabra)
    palabra=""
i =0 
def factor():
    if i>= len(token):
        return False

    if token[i]=="not":
        i+=1
        return factor()
    elif token[i]=="true" or token=="and":
        i+=1
        return True
    elif token[i]=="(":
        i+=1
        if expresion_logica()==False:
            return False
        if i>=len(token) or token[i]!=")":
            return False
        i+=1
        return True
    return False
def termino():
    if factor()==False:
        return False:
    while i<len(token) and token[i]=="and":
        i+=1
        if factor()==False:
            return False
    return True
def expresion_logica():
    if termino()==False:
        return False
    while i<len(token) and token[i]=="or":
        i+=1
        if termino==False:
            return False
    return True:
