'''

NOMES DOS INTEGRANTES DO GRUPO
ATIVIDADE 1

Felipe Mendes Jaquer – RA: 626102747
Nelson de Oliveira Félix – RA: 626101939
Eduardo Matias de Jesus – RA: 626103531
Kayque Rodrigues Lira – RA: 625203438
Gabrielly de Freitas Pereira - RA: 625105281



'''



class Alunos:
    def __init__ (self, nome, ra, AV1, AV2):
        self.nome = nome
        self.ra = ra
        self.AV1 = AV1
        self.AV2 = AV2
    
    def soma_notas(self):
        return self.AV1 + self.AV2
    
    def media(self):
        return (self.AV1 + self.AV2) / 2


lista_alunos = []

while True:
    print("\n--- Cadastro de Alunos ---")

    nome = input("Nome: ")
    ra = int(input("RA: "))
    av1 = float(input("Nota AV1: "))
    av2 = float(input("Nota AV2: "))

    aluno = Alunos(nome, ra, av1, av2)
    lista_alunos.append(aluno)

    continuar = input("Deseja adicionar outro aluno? (s/n): ").lower()
    if continuar != 's':
        break

lista_medias = []

for aluno in lista_alunos:
    lista_medias.append(aluno.media())


print("\n--- Lista de Alunos ---")

for aluno in lista_alunos:
    print(f"Nome: {aluno.nome}")
    print(f"RA: {aluno.ra}")
    print(f"AV1: {aluno.AV1}")
    print(f"AV2: {aluno.AV2}")
    print(f"Soma das notas: {aluno.soma_notas()}")
    print("----------------------")



lista_resultados = []

for aluno in lista_alunos:
    lista_resultados.append((aluno.nome, aluno.media()))

print("\n--- Lista de Médias ---")

for nome, media in lista_resultados:
    print(f"Nome: {nome} | Média: {media}")


if len(lista_alunos) > 0:
    soma_medias = 0

    for aluno in lista_alunos:
        soma_medias += aluno.media()

    media_turma = soma_medias / len(lista_alunos)

    print("\n--- Média da Turma ---")
    print(f"Média geral da turma: {media_turma}")
else:
    print("Nenhum aluno cadastrado.")


