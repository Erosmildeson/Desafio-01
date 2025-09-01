CONSTANTE_BONUS = 1000



# 1) O programa deve começar solicitando ao usuário que insira seu nome.
nome_usuario = input("digite seu primeiro Nome: ")


# 2) Em seguida, o programa deve pedir ao usuário para inserir o valor do seu salário. 
# converta a entrada para um numero de ponto flutuante.
salario_usuario = float(input("Digite seu Salario: "))


# 3) Depois, o programa deve solicitar a porcentagem do bônus recebido pelo usuário, que também pode ser um número decimal.
# converta a entrada para um numero de ponto flutuante.
bonus_salario = float(input("Digite o valor do seu Bonus: "))


# 4) O cálculo do KPI do bônus de 2024 é de 1000 + salario * bônus
valor_do_bonus = CONSTANTE_BONUS + salario_usuario * bonus_salario


# 5) Imprima a mensagem personalizada incluindo o nome do usuário e o valor do bonus
print(f"O usuario {nome_usuario} possui o bonus de {valor_do_bonus}")

