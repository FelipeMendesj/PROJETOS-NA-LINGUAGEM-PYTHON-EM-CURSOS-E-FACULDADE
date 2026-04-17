
# CRIANDO A FUNÇÃO DE VALIDAÇÃO

def validar_senha(senha): 

# CRIANDO OS DICIONARIOS

    maiusculas = {chr(i): True for i in range(65, 91)}    # A-Z
    minusculas = {chr(i): True for i in range(97, 123)}   # a-z
    numeros = {str(i): True for i in range(10)}           # 0-9
    especiais = {"!": True, "@": True, "#": True, "$": True, "%": True, "&": True, "*": True}

    # PARA INICIAR O LAÇO

    tem_maiuscula = 0
    tem_minuscula = 0
    tem_numero = 0
    tem_especial = 0


    # VALIDAÇÕES PARA A SENHA DIGITADA 

    for c in senha:
        if c in maiusculas:
            tem_maiuscula = True
        elif c in minusculas:
            tem_minuscula = True
        elif c in numeros:
            tem_numero = True
        elif c in especiais:
            tem_especial = True


# LISTA PARA MOSTRAR TODOS OS ERROS QUE PODEM APARECER DE ACORDO COM O QUE FOI PEDIDO

    erros = []

    if len(senha) < 8:
        erros.append("A senha deve ter pelo menos 8 caracteres")

    if not tem_maiuscula:
        erros.append("Falta letra maiúscula")

    if not tem_minuscula:
        erros.append("Falta letra minúscula")

    if not tem_numero:
        erros.append("Falta número")

    if not tem_especial:
        erros.append("Falta caractere especial (!, @, #, etc)")

    return erros


# TITULO DO PROGRAMA E PRINT PARA EXIBIR RESULTADO 

print('*'*20)
print('Validação de senha')
print('*'*20)

senha = input('Digite a sua senha: ')

resultado = validar_senha(senha)   

if not resultado:
    print("Senha forte!")
else:
    print("Senha inválida:")
    for erro in resultado:
        print("-", erro)