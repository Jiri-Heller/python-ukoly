def cislo_na_text(cislo):
    if cislo >= 0 and cislo <= 9:
        return(str(cislo))
    elif cislo == 10:
        return("A")
    elif cislo == 11:
        return("B")
    elif cislo == 12:
        return("C")
    elif cislo == 13:
        return("D")
    elif cislo == 14:
        return("E")
    elif cislo == 15:
        return("F")
    else:
        return("?")
def fromDEC(cislo, zaklad): # zaklad je maximální číslice
    prevedene_cislo = ""
    while cislo>0:
        zbytek = cislo % zaklad
        prevedene_cislo = cislo_na_text(zbytek) + prevedene_cislo
        cislo//=zaklad
    return prevedene_cislo
x=1
while True:
    print( str(x) + " " + fromDEC(x,2) + " " + fromDEC(x,8) + " " + fromDEC(x,16))
    x+=1
    if x==1000:
        break