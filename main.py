numero1 = float( input("escolha um numero"))
numero2 = float( input("escolha outro"))
conta = input("qual tipo de conta voce quer fazer?")

vezes = numero1 * numero2
mais = numero1 + numero2
dividir = numero1 / numero2
menos = numero1 - numero2

if vezes:  
    print(numero1 * numero2 )
else:

    if mais:  
        print(numero1 + numero2)
    else:
        if dividir:  
            print(numero1 / numero2)
        else:
            if menos: 
                print(numero1 - numero2)