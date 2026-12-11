# Agenda da WMC'S Barbearia - versão 5
# Novidade: guarda todos os agendamentos numa lista e mostra no final
# Feita em 2026-12-11, com o que o Danilo já aprendeu:
# variável, input, print, f-string, lista, for, if, while, in e .lower()

print("Olá! Bem-vindo à WMC'S Barbearia")
print("Vamos agendar seu horário?")

# Lista de serviços, preços e duração
# O número na lista começa em 0, por isso mostramos i + 1
servicos = ["Corte de cabelo", "Barba", "Corte + barba", "Corte + sobrancelha", "Pezinho", "Sobrancelha", "Hidratação profunda", "Alisamento Americano"]
precos = [40, 30, 70, 45, 10, 10, 30, 45]
duracao = ["45min", "30min", "1h", "45min", "15min", "15min", "30min", "30min"]

# Horários que já estão ocupados neste dia
# Fica fora do while, para não apagar quando começa outro agendamento
horarios_ocupados = ["09:30", "10:30"]

# Lista com todos os agendamentos feitos neste programa
# Também fica fora do while, para guardar todos, não só o último
agendamentos = []

# O while True repete o agendamento até o cliente dizer que não quer outro
while True:
    nome = input("\nQual é o seu nome? ")

    print(f"\nOlá, {nome}! Escolha um serviço:")
    for i in range(len(servicos)):
        print(f"{i + 1} - {servicos[i]} - {duracao[i]} - R$ {precos[i]},00")

    escolha = int(input("\nDigite o número do serviço: "))

    if escolha < 1 or escolha > 8:
        print("Número inválido. Comece de novo e escolha de 1 a 8.")
        continue

    servico = servicos[escolha - 1]
    preco = precos[escolha - 1]
    tempo = duracao[escolha - 1]

    print(f"\nVocê escolheu: {servico} - {tempo} - R$ {preco},00")

    dia = input("Em que dia você quer agendar? (ex.: 18/12) ")
    hora = input("Em que horário? (ex.: 09:30) ")

    # Enquanto o horário estiver ocupado, pede outro
    # O 'in' verifica se a hora está dentro da lista
    while hora in horarios_ocupados:
        print(f"O horário {hora} já está ocupado. Escolha outro.")
        hora = input("Em que horário? (ex.: 09:30) ")

    # Guarda o horário novo na lista de ocupados
    horarios_ocupados.append(hora)

    # Pede o WhatsApp só depois de escolher o serviço, o dia e a hora
    # No Markey ele é pedido antes de mostrar qualquer coisa
    whatsapp = input("Qual é o seu WhatsApp? (ex.: (34) 99999-9999) ")

    print(f"\nAgendamento confirmado!")
    print(f"{nome}, seu {servico} está marcado para o dia {dia} às {hora}.")
    print(f"Valor: R$ {preco},00 - Duração: {tempo}")
    print(f"Vamos confirmar pelo WhatsApp: {whatsapp}")

    # Guarda o agendamento completo na lista, como uma frase só
    agendamentos.append(f"{dia} às {hora} - {nome} - {servico} - R$ {preco},00")

    # .lower() deixa a resposta em minúsculo, então "Sim" e "SIM" também valem
    outro = input("\nQuer fazer outro agendamento? (sim/nao) ").lower()
    if outro != "sim":
        print("\nObrigado! Até lá!")
        break

# Mostra todos os agendamentos feitos, com um for
print("\nAgendamentos do dia:")
for agendamento in agendamentos:
    print(f"- {agendamento}")
print(f"Total de agendamentos: {len(agendamentos)}")
