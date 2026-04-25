dados = [
    "algoritmos e estruturas de dados",
    "desenvolvimento back end",
    "busca binaria e linear",
    "otimizacao de sistemas",
    "programacao em python"
]

def busca_simples(termo, lista):
    resultados = []
    
    for item in lista:
        if termo.lower() in item.lower():
            resultados.append(item)
    
    return resultados


# Teste
termo_busca = input("Digite o termo de busca: ")
resultado = busca_simples(termo_busca, dados)

if resultado:
    print("\nResultados encontrados:")
    for r in resultado:
        print("-", r)
else:
    print("\nNenhum resultado encontrado.")
    