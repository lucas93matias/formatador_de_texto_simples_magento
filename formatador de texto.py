import re

def formatar_skus_flexivel():
    print("--- FORMATADOR MESTRE DE SKUS ---")
    
    # 1. ENTRADA DE DADOS
    print("\nPASSO 1: Cole seus SKUs abaixo.")
    print("(Após colar, aperte ENTER duas vezes para processar)")
    
    linhas = []
    while True:
        linha = input()
        if not linha: # Se a linha estiver vazia (apenas um Enter), sai do loop
            break
        linhas.append(linha)
    
    texto_bruto = " ".join(linhas).upper()

    # 2. LÓGICA DE IDENTIFICAÇÃO (REGEX)
    padrao = r'[A-Z]{2,3}\d{3,4}'
    skus = re.findall(padrao, texto_bruto)

    if not skus:
        print("\n[!] Nenhum SKU encontrado. Tente novamente.")
        return

    # 3. ESCOLHA DO FORMATO
    print(f"\nForam encontrados {len(skus)} SKUs.")
    print("PASSO 2: Escolha o formato de saída:")
    print("1 - Magento (Vírgula, SEM espaço)")
    print("2 - Leitura (Vírgula + Espaço)")
    print("3 - Sheets (Vertical)")
    
    # Aqui eu corrigi o seu erro: input deve receber a variável da escolha
    opcao = input("\nDigite o número da opção e aperte Enter: ")

    # 4. EXIBIÇÃO DO RESULTADO
    print("\n" + "="*40)
    if opcao == '1':
        print(",".join(skus))
    elif opcao == '2':
        print(", ".join(skus))
    elif opcao == '3':
        print("\n".join(skus))
    else:
        print("Opção inválida!")
    print("="*40)

if __name__ == "__main__":
    formatar_skus_flexivel()