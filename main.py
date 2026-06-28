import unicodedata

# 1. EXPANSÃO DA BASE DE DADOS
# Agora usamos uma lista de dicionários. Cada item é um "objeto" completo.
dados_cursos = [
    {
        "titulo": "Algoritmos e Estruturas de Dados",
        "descricao": "Aprenda a lógica de programação, pilhas, filas, listas e complexidade de algoritmos.",
        "tags": "logica, dados, computacao, performance"
    },
    {
        "titulo": "Desenvolvimento Back-End",
        "descricao": "Criação de APIs, regras de negócio e integração com bancos de dados utilizando Python e Java.",
        "tags": "web, servidor, api, sql"
    },
    {
        "titulo": "Busca Binária e Linear",
        "descricao": "Entenda a diferença entre algoritmos de busca sequencial e busca binária otimizada.",
        "tags": "algoritmos, ordenacao, otimizacao"
    },
    {
        "titulo": "Otimização de Sistemas",
        "descricao": "Técnicas avançadas para tornar seu código mais rápido e consumir menos memória.",
        "tags": "performance, refatoracao, clean code"
    },
    {
        "titulo": "Programação em Python",
        "descricao": "Curso do zero ao avançado na linguagem mais popular para Data Science e Machine Learning.",
        "tags": "python, iniciante, automacao, dados"
    }
]

def remover_acentos(texto):
    """Função auxiliar para remover acentos e caracteres especiais."""
    return "".join(
        c for c in unicodedata.normalize('NFD', texto)
        if unicodedata.category(c) != 'Mn'
    )

def busca_multicriterio(termo, lista_cursos):
    """
    Busca o termo dentro do Título, da Descrição e também das Tags do curso.
    """
    resultados = []
    
    # Normaliza o termo de busca (minúsculo, sem acentos e sem espaços extras)
    termo_limpo = remover_acentos(termo.lower().strip())
    palavras_busca = termo_limpo.split()
    
    if not palavras_busca:
        return resultados

    for curso in lista_cursos:
        # Criamos uma grande string que junta tudo o que sabemos sobre o curso
        # Isso permite buscar por termos que estão na descrição ou nas tags!
        texto_completo = f"{curso['titulo']} {curso['descricao']} {curso['tags']}"
        texto_completo_limpo = remover_acentos(texto_completo.lower())
        
        corresponde = True
        # O curso precisa conter TODAS as palavras que o usuário digitou
        for palavra in palavras_busca:
            if palavra not in texto_completo_limpo:
                corresponde = False
                break
        
        if corresponde:
            # Se bateu, adicionamos o dicionário do curso inteiro nos resultados
            resultados.append(curso)
            
    return resultados


# --- 2. SISTEMA DE MENU INTERATIVO ---

print("=" * 50)
print("     BEM-VINDO AO SISTEMA DE BUSCA DE CURSOS     ")
print("=" * 50)

while True:
    print("\nOpções:")
    print("[ 1 ] Fazer uma busca")
    print("[ 0 ] Sair do sistema")
    
    opcao = input("Escolha uma opção: ").strip()
    
    if opcao == "0":
        print("\nSaindo do sistema... Até logo!")
        break # Quebra o loop 'while' e encerra o programa
        
    elif opcao == "1":
        termo_busca = input("\nDigite o termo (ex: dados, api, iniciante): ")
        
        # Executa a busca na nossa nova base de dados rica
        resultados_encontrados = busca_multicriterio(termo_busca, dados_cursos)
        
        if resultados_encontrados:
            print(f"\n✨ {len(resultados_encontrados)} curso(s) encontrado(s):")
            print("-" * 40)
            
            # Como o resultado agora é uma lista de dicionários,
            # nós formatamos a exibição na tela de forma bonita:
            for curso in resultados_encontrados:
                print(f"📚 TÍTULO: {curso['titulo']}")
                print(f"📖 Descrição: {curso['descricao']}")
                print(f"🏷️  Tags: {curso['tags']}")
                print("-" * 40)
        else:
            print("\n❌ Nenhum curso corresponde à sua busca. Tente palavras-chave diferentes!")
            
    else:
        print("\n⚠️ Opção inválida! Digite apenas 1 ou 0.")
