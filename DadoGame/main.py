import random

dado1 = [1,2,3,4,5,6]
dado2 = [1,2,3,4,5,6]
tiradas = 15
lista_repetidos = {}
porcentaje_de_cada_numero = {}

def main():

    for i in range(tiradas):
        resultado_dado1 = random.choice(dado1)
        resultado_dado2 = random.choice(dado2)

        suma_valores_dados = resultado_dado1 + resultado_dado2
        
        if suma_valores_dados in lista_repetidos:
            lista_repetidos[suma_valores_dados] += 1
        else:
            lista_repetidos[suma_valores_dados] = 1

    for numero, cantidad in lista_repetidos.items():
        porcentaje_de_cada_numero[numero] = (cantidad / tiradas) * 100 


    print("\n--- HISTOGRAMA DE SUMA DE DADOS ---")
    for numero in range(2, 13):
        cantidad = lista_repetidos.get(numero, 0)
        porcentaje = porcentaje_de_cada_numero.get(numero, 0.0)
        
        barra = "█" * int(porcentaje * 2)  # Genera la longitud de la barra
        print(f"Suma {numero:>2} | {barra:<36} {porcentaje:5.2f}% ({cantidad} veces)")

if __name__ == "__main__":
    main()