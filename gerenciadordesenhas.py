import sqlite3 

MASTER_PASSWORD = "123456"

senha = input("Insira sua senha master:   ")
if senha != MASTER_PASSWORD:
    print("Senha invalida! Encerrando . . . ")
    exit()

conn = sqlite3.connect('passwords.db')

cursor = conn.cursor()

cursor.execute(''' 
CREATE TABLE IF NOT EXISTS users (
    service TEXT NOT NULL,               
    username TEXT NOT NULL,           
    password TEXT NOT NULL    
 );
''')

def menu ():
    print(" * * * * * * * * * * * * * * * *")
    print(" * i : inserir nova senha      *")
    print(" * l : listar serviços salvos  *")
    print(" * r : recuperar uma senha     *")
    print(" * s : sair                    *")
    print(" * * * * * * * * * * *         *")

 
# VALIDAÇÃO DE SENHA 


def validar_senha_forte(password):
    if len(password) < 8:
        print("A senha deve ter pelo menos 8 caracteres.")
        return False

    tem_maiuscula = any(c.isupper() for c in password)
    tem_minuscula = any(c.islower() for c in password)
    tem_numero = any(c.isdigit() for c in password)
    tem_especial = any(c in "!@#$%^&*()-_=+[]{};:,.<>?/|" for c in password)

    if not tem_maiuscula:
        print("A senha precisa ter pelo menos uma letra MAIÚSCULA.")
        return False

    if not tem_minuscula:
        print("A senha precisa ter pelo menos uma letra minúscula.")
        return False

    if not tem_numero:
        print("A senha precisa ter pelo menos um número.")
        return False

    if not tem_especial:
        print("A senha precisa ter pelo menos um caractere especial.")
        return False

    return True


# VALIDAÇÃO

def get_pasword(service):
    cursor.execute(f'''
        SELECT username, password FROM users
        WHERE service = '{service}'
''')
    if cursor.rowcount == 0:
        print("Serviço não cadastrado (use 'l' para verificar os serviços).")
    else:
        for user in cursor.fetchall(): 
            print(user)


def insert_password(service, username, password):
    cursor.execute(f'''
        INSERT INTO users (service, username, password)
        VALUES ('{service}','{username}','{password}')
    ''')
    conn.commit()

def show_services():
    cursor.execute('''
        SELECT service FROM users;                
''')
    for service in cursor.fetchall():
        print(service)


while True: 
    menu()
    op = input("O que deseja fazer?")
    if op not in ['l','i','r','s' ]:
        print('Opção invalida!')
        continue
    if op =='s':
        print('*********************************************** ENCERRANDO PROGRAMA ***********************************************')
        break
    if op == 'i':
        service = input('Qual o nome do serviço? ')
        username = input('Qual o nome do usuario? ')
    while True:
        password = input('Qual a senha? ')
    
        if validar_senha_forte(password):
            break
    else:
        print("Tente novamente.\n")

    insert_password(service, username, password)
    
    if op == 'l':
        show_services()

    if op == 'r':
        service = input('Qual o serviço para o qual quer a senha ?')
        get_pasword(service)

conn.close()