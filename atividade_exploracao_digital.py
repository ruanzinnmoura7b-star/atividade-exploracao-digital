
# ATIVIDADE COMPLEMENTAR 1 - EXPLORAÇÃO DIGITAL
# Aluno: Ruan Carlos Moura de Arruda
# RA: 1362313804


# 1. Conversor de Medidas
print("\n--- 1. Conversor de Medidas ---")
metros = float(input("Digite um valor em metros: "))
centimetros = metros * 100
milimetros = metros * 1000
print(f"{metros} metros = {centimetros} cm = {milimetros} mm")

# 2. Calculadora de Desconto
print("\n--- 2. Calculadora de Desconto ---")
preco = float(input("Digite o preço do produto: "))
desconto = float(input("Digite o percentual de desconto: "))
novo_preco = preco - (preco * desconto / 100)
print(f"Preço original: R$ {preco:.2f}")
print(f"Preço com desconto: R$ {novo_preco:.2f}")

# 3. Analisador de Nome
print("\n--- 3. Analisador de Nome ---")
nome = input("Digite seu nome completo: ")
print(f"Quantidade de caracteres: {len(nome)}")
print(f"Nome em maiúsculas: {nome.upper()}")

# 4. Cálculo de Idade em Dias
print("\n--- 4. Cálculo de Idade em Dias ---")
nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
dias = idade * 365
print(f"Olá {nome}, você já viveu aproximadamente {dias} dias")

# 5. Reajuste Salarial
print("\n--- 5. Reajuste Salarial ---")
salario = float(input("Digite o salário atual: "))
novo_salario = salario * 1.15
print(f"Salário antigo: R$ {salario:.2f}")
print(f"Novo salário com aumento: R$ {novo_salario:.2f}")

# 6. Par ou Ímpar
print("\n--- 6. Par ou Ímpar ---")
numero = int(input("Digite um número inteiro: "))
if numero % 2 == 0:
    print("Número par")
else:
    print("Número ímpar")

# 7. Maior de Três
print("\n--- 7. Maior de Três ---")
n1 = int(input("Digite o primeiro número: "))
n2 = int(input("Digite o segundo número: "))
n3 = int(input("Digite o terceiro número: "))

if n1 >= n2 and n1 >= n3:
    maior = n1
elif n2 >= n1 and n2 >= n3:
    maior = n2
else:
    maior = n3

if n1 <= n2 and n1 <= n3:
    menor = n1
elif n2 <= n1 and n2 <= n3:
    menor = n2
else:
    menor = n3

print(f"Maior número: {maior}")
print(f"Menor número: {menor}")

# 8. Tabuada
print("\n--- 8. Tabuada ---")
num = int(input("Digite um número: "))
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")

# 9. Validador de Senha
print("\n--- 9. Validador de Senha ---")
senha = ""
while senha != "Java2026":
    senha = input("Digite a senha: ")
    if senha != "Java2026":
        print("Senha Incorreta")
print("Acesso Garantido")

# 10. Estatísticas de Array
print("\n--- 10. Estatísticas de Array ---")
numeros = []

for i in range(5):
    valor = float(input(f"Digite o {i+1}º número: "))
    numeros.append(valor)

maior = numeros[0]
menor = numeros[0]
soma = 0

for n in numeros:
    if n > maior:
        maior = n
    if n < menor:
        menor = n
    soma += n

media = soma / len(numeros)

print(f"Maior valor: {maior}")
print(f"Menor valor: {menor}")
print(f"Média: {media:.2f}")

# 11. Busca em Lista
print("\n--- 11. Busca em Lista ---")
produtos = ["Arroz", "Feijão", "Macarrão", "Leite", "Café"]

busca = input("Digite o nome de um produto: ")

if busca in produtos:
    print("Produto encontrado na lista")
else:
    print("Produto NÃO encontrado")

# 12. Sistema de Cadastro
print("\n--- 12. Sistema de Cadastro ---")

class Aluno:
    def __init__(self, nome, idade, notas):
        self.nome = nome
        self.idade = idade
        self.notas = notas

    def calcular_media(self):
        return sum(self.notas) / len(self.notas)

    def verificar_situacao(self):
        media = self.calcular_media()
        return "Aprovado" if media >= 7 else "Reprovado"

nome = input("Digite o nome do aluno: ")
idade = int(input("Digite a idade: "))

notas = []
for i in range(3):
    nota = float(input(f"Digite a {i+1}ª nota: "))
    notas.append(nota)

aluno = Aluno(nome, idade, notas)

media = aluno.calcular_media()
situacao = aluno.verificar_situacao()

print(f"Aluno: {aluno.nome}")
print(f"Média: {media:.2f}")
print(f"Situação: {situacao}")
