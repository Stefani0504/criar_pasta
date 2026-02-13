"""
 Atividade Prática - Criador de Pastas Automáticos | Dia 12/02
 
🎯 Caso de Uso Real
Você foi contratado por uma empresa que organiza documentos por cliente.
Todos os dias, novos clientes chegam e precisam ter uma pasta criada com o nome deles.
Para evitar erros e retrabalho, a empresa pediu que você desenvolvesse um pequeno programa em Python que:
Pergunte o nome da pasta
Crie a pasta automaticamente
Informe se a pasta já existe
 
📋 O que o programa deve fazer
Perguntar ao usuário:
Verificar se a pasta já existe:
Se não existir, criar a pasta
Se já existir, mostrar a mensagem:
Mostrar uma mensagem de sucesso caso a pasta seja criada:
 
🧠 Conceitos que deverão ser utilizados
input()
if / else
Biblioteca os
os.path.exists()
os.mkdir() ou os.makedirs()
 
💡 Comportamento esperado
 
Caso 1 – Pasta nova
Digite o nome da pasta que deseja criar: cliente123 Pasta criada com sucesso! 
 
Caso 2 – Pasta já existente
Digite o nome da pasta que deseja criar: cliente123 Essa pasta já existe! 

"""

import os

nome_pasta = input("Digite nome da pasta")


if not os.path.exists(nome_pasta):
    print("Pasta criada!!")

    os.mkdir(nome_pasta)

else:
    print("Essa pasta ja existe!")


 
    