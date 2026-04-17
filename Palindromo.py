# TITULO 

print ('*'*20)
print ('VERIFICADOR DE PALINDROMO')
print ('*'*20)

# O enunciado pediu para verificar somente a palavra, então caso o usuario digite uma frase vai apresentar um erro e vai solicitar que digite a palavra novamente

while True:

    palavra = str(input('Digite uma palavra e verifique se é um PALINDROMO: ')).upper().strip() # comanda ja tira todos os espaços que o usuario pode deixar e tambem ja deixa tudo maiusculo 

    if " " in palavra: # validação para se certificar que o usuario não digite uma frase
        print("Não pode ter espaços!")
    else: 
       break  # se digitou somente a palavra, o programa segue para a validação do palindromo


inverso = palavra[::-1] # Armazena a string para fazer a comparação depois


#validação de palindromo 

if inverso == palavra:
    print('Temos um palindromo !')
else: 
    print('Você digitou uma palavra valida mas após a analise foi confirmado que não se trata de um palindromo.')