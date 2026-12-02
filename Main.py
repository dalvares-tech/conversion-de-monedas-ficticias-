Valor_dolar= 3512
Valor_euro= 3820
def pesos_a_dolares():
    Pesos = float(input("ingresa la cantidad en pesos: "))  
    dolares = Pesos / Valor_dolar
    print(f"equivale a: {dolares:.2f} dolares")

def dolares_a_pesos():
    Dolares = float(input("ingresa la cantidad en dolares: "))  
    pesos = Dolares * Valor_dolar
    print(f"equivale a: {pesos:.2f} pesos")
    
def pesos_a_euros():
    pesos = float(input("ingresa la cantidad en pesos: "))
    euros = pesos / Valor_euro
    print(f"equivale a: {euros:.2f} euros")
def euros_a_pesos():
    euros= float(input("ingrese la cantidad en euros: "))
    pesos=  euros * Valor_euro
    print(f"equivale a:{pesos:.2f} pesos")
def main():
    while True:
        print("\n=== CONVERSOR DE MONEDAS FICTICIAS ==")
        print("1. pesos a dolares ")
        print("2. Dolares a pesos ")
        print("3. pesos a euros")
        print("4. euros a pesos")
        print("0. salir")

        opcion= (input("elige una opcion: "))
        if opcion == "1":
            pesos_a_dolares()
        elif opcion == "2":
            dolares_a_pesos()
        elif opcion == "3":
            pesos_a_euros()
        elif opcion == "4":
            euros_a_pesos()
        elif opcion == "0":
            print("saliendo")
            break
        else:
            print("opcion no valida")
if __name__ ==  "__main__":
    main()
