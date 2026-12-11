# Agente da WMC'S Barbearia - versão com linguagem natural (simulada)
# Feita em 2026-12-11
#
# ATENÇÃO: esta versão é uma simulação para estudar.
# O LLM de verdade ainda não está ligado aqui, porque ele precisa
# de uma chave de API, que tem custo e precisa da sua autorização.
# O que o LLM faria é o que este código faz com palavras-chave:
# ler a frase do cliente e descobrir o serviço.
# Quando ligarmos o LLM, só essa parte muda. O resto continua igual.

servicos = ["Corte de cabelo", "Barba", "Corte + barba", "Corte + sobrancelha", "Pezinho", "Sobrancelha", "Hidratação profunda", "Alisamento Americano"]
precos = [40, 30, 70, 45, 10, 10, 30, 45]
duracao = ["45min", "30min", "1h", "45min", "15min", "15min", "30min", "30min"]
horarios_ocupados = ["09:30", "10:30"]
agendamentos = []

print("Olá! Sou o secretário virtual da WMC'S Barbearia.")
print("Pode escrever como você fala, por exemplo:")
print("'Quero cortar o cabelo amanhã às 11:30'\n")

while True:
    frase = input("Você: ").lower()

    if frase == "sair":
        break

    # O LLM faria isto: entender o serviço na frase
    # Aqui a gente simula com palavras-chave e 'in'
    # Usamos "cort" para pegar "corte" e "cortar"
    if "cort" in frase and "barba" in frase:
        escolha = 3
    elif "cort" in frase and "sobrancelha" in frase:
        escolha = 4
    elif "cort" in frase:
        escolha = 1
    elif "barba" in frase:
        escolha = 2
    elif "pezinho" in frase:
        escolha = 5
    elif "sobrancelha" in frase:
        escolha = 6
    elif "hidrata" in frase:
        escolha = 7
    elif "alisamento" in frase:
        escolha = 8
    else:
        print("\nAgente: não entendi o serviço. Quer corte, barba, ou outro da lista?")
        print("Serviços: Corte de cabelo R$ 40, Barba R$ 30, Corte + barba R$ 70, Corte + sobrancelha R$ 45, Pezinho R$ 10, Sobrancelha R$ 10, Hidratação R$ 30, Alisamento R$ 45")
        continue

    servico = servicos[escolha - 1]
    preco = precos[escolha - 1]
    tempo = duracao[escolha - 1]

    nome = input("\nAgente: qual é o seu nome? ")
    dia = input("Agente: em que dia você quer agendar? (ex.: 18/12) ")
    hora = input("Agente: em que horário? (ex.: 11:30) ")

    while hora in horarios_ocupados:
        print(f"Agente: o horário {hora} já está ocupado. Escolha outro.")
        hora = input("Agente: em que horário? (ex.: 11:30) ")

    horarios_ocupados.append(hora)
    whatsapp = input("Agente: qual é o seu WhatsApp para confirmar? ")

    print(f"\nAgendamento confirmado!")
    print(f"{nome}, seu {servico} está marcado para o dia {dia} às {hora}.")
    print(f"Valor: R$ {preco},00 - Duração: {tempo}")
    print(f"Vamos confirmar pelo WhatsApp: {whatsapp}")

    agendamentos.append(f"{dia} às {hora} - {nome} - {servico} - R$ {preco},00")

    outro = input("\nAgente: quer agendar outro horário? (sim/nao) ").lower()
    if outro != "sim":
        break

print("\nAgendamentos do dia:")
for agendamento in agendamentos:
    print(f"- {agendamento}")
print(f"Total de agendamentos: {len(agendamentos)}")
