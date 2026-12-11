# Agente da WMC'S Barbearia - versão com Gemini de verdade
# Feita em 2026-12-11
# Modelo usado: gemini-3.5-flash-lite, no plano free do Gemini
# A chave NÃO está neste arquivo. Ela fica na variável de ambiente GEMINI_API_KEY.
# Nunca escreva a chave aqui, nem mande ela no chat.
#
# Para rodar, no terminal, antes de abrir o Python:
#   export GEMINI_API_KEY="sua_chave_aqui"
#   python3 agente_barbearia_gemini.py
# No Windows, use: set GEMINI_API_KEY=sua_chave_aqui
#
# O que o Gemini faz aqui: ler a frase do cliente e devolver um JSON
# com serviço, dia, hora e nome. O resto continua em Python:
# conferir horário ocupado, pedir o que falta, confirmar e guardar.

import json
import os
import re
import urllib.error
import urllib.request

MODELO = "gemini-3.5-flash-lite"
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODELO}:generateContent"

CHAVE = os.environ.get("GEMINI_API_KEY")

SERVICOS = ["Corte de cabelo", "Barba", "Corte + barba", "Corte + sobrancelha", "Pezinho", "Sobrancelha", "Hidratação profunda", "Alisamento Americano"]
PRECOS = [40, 30, 70, 45, 10, 10, 30, 45]
DURACAO = ["45min", "30min", "1h", "45min", "15min", "15min", "30min", "30min"]

PROMPT_DO_AGENTE = """Você é o secretário virtual da WMC'S Barbearia, em Sacramento/MG.
Serviços: Corte de cabelo 45min R$40; Barba 30min R$30; Corte + barba 1h R$70;
Corte + sobrancelha 45min R$45; Pezinho 15min R$10; Sobrancelha 15min R$10;
Hidratação profunda 30min R$30; Alisamento Americano 30min R$45.
Responda SOMENTE com um JSON, sem texto fora dele, neste formato:
{"servico": "nome exato da lista ou null", "dia": "como o cliente disse ou null", "hora": "HH:MM ou null", "nome": "nome ou null"}
A hora é só HH:MM, sem palavras como "As" ou "às". Exemplo: "13:00", não "As 13:00".
Se o cliente não disse um dado, use null. Não invente nenhum dado."""

def limpar_hora(hora):
    """Tira palavras da hora e deixa só HH:MM. Exemplo: "As 13:00" vira "13:00"."""
    if not hora:
        return hora
    achado = re.search(r"(\d{1,2}):(\d{2})", str(hora))
    if achado:
        return f"{int(achado.group(1)):02d}:{achado.group(2)}"
    return hora

def chamar_gemini(frase):
    """Manda a frase para o Gemini e devolve o JSON com os dados do agendamento."""
    corpo = {
        "systemInstruction": {"parts": [{"text": PROMPT_DO_AGENTE}]},
        "contents": [{"parts": [{"text": frase}]}],
        "generationConfig": {"responseMimeType": "application/json"},
    }
    dados = json.dumps(corpo).encode("utf-8")
    pedido = urllib.request.Request(URL, data=dados, method="POST")
    pedido.add_header("Content-Type", "application/json")
    pedido.add_header("x-goog-api-key", CHAVE)

    with urllib.request.urlopen(pedido, timeout=30) as resposta:
        resultado = json.loads(resposta.read().decode("utf-8"))

    texto = resultado["candidates"][0]["content"]["parts"][0]["text"]
    return json.loads(texto)

def main():
    if not CHAVE:
        print("Falta a chave do Gemini.")
        print("No terminal, rode antes: export GEMINI_API_KEY=\"sua_chave_aqui\"")
        print("Depois rode de novo: python3 agente_barbearia_gemini.py")
        print("Nunca escreva a chave dentro deste arquivo.")
        return

    horarios_ocupados = ["09:30", "10:30"]
    agendamentos = []

    print("Olá! Sou o secretário virtual da WMC'S Barbearia.")
    print("Pode escrever como você fala, por exemplo:")
    print("'Quero cortar o cabelo amanhã às 11:30, meu nome é Danilo'\n")

    while True:
        try:
            frase = input("Você: ")
        except EOFError:
            break
        if frase.lower() == "sair":
            break

        try:
            dados = chamar_gemini(frase)
        except urllib.error.HTTPError as erro:
            if erro.code == 400:
                print("\nAgente: a chave do Gemini parece inválida. Confira a chave e tente de novo.")
            elif erro.code == 429:
                print("\nAgente: passei do limite free por agora. Espere um pouco e tente de novo.")
            else:
                print(f"\nAgente: o Gemini respondeu com erro {erro.code}. Tente de novo.")
            continue
        except Exception:
            print("\nAgente: não consegui falar com o Gemini agora. Verifique sua internet e tente de novo.")
            continue

        servico = dados.get("servico")
        dia = dados.get("dia")
        hora = limpar_hora(dados.get("hora"))
        nome = dados.get("nome")

        if servico not in SERVICOS:
            print("\nAgente: não entendi o serviço. Quer corte, barba, ou outro da lista?")
            print("Serviços: Corte de cabelo R$ 40, Barba R$ 30, Corte + barba R$ 70, Corte + sobrancelha R$ 45, Pezinho R$ 10, Sobrancelha R$ 10, Hidratação R$ 30, Alisamento R$ 45")
            continue

        indice = SERVICOS.index(servico)
        preco = PRECOS[indice]
        tempo = DURACAO[indice]
        print(f"\nAgente: entendi, {servico} - {tempo} - R$ {preco},00")

        if not nome:
            nome = input("Agente: qual é o seu nome? ")
        if not dia:
            dia = input("Agente: em que dia você quer agendar? (ex.: 18/12) ")
        if not hora:
            hora = limpar_hora(input("Agente: em que horário? (ex.: 11:30) "))

        while hora in horarios_ocupados:
            print(f"Agente: o horário {hora} já está ocupado. Escolha outro.")
            hora = limpar_hora(input("Agente: em que horário? (ex.: 11:30) "))

        horarios_ocupados.append(hora)
        whatsapp = input("Agente: qual é o seu WhatsApp para confirmar? ")

        print("\nAgendamento confirmado!")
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

if __name__ == "__main__":
    main()
