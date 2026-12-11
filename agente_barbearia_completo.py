# Agente da WMC'S Barbearia - versão completa com Gemini
# Feita em 2026-12-11
#
# Usa a chave do Gemini que já está guardada no conector custom.gemini.
# Não precisa digitar a chave no terminal e a chave não está neste arquivo.
# O agente chama o ajudante do conector, que fala com o Gemini.
# O Gemini só entende a frase e devolve um JSON.
# O resto é Python: conferir horário, pedir o que falta, confirmar e guardar.

import json
import os
import re
import subprocess
import sys
import time
from datetime import date

# Arquivo onde os agendamentos ficam guardados, na mesma pasta deste programa
# Assim eles não somem quando o programa fecha
ARQUIVO_AGENDAMENTOS = os.path.join(os.path.dirname(__file__), "agendamentos.txt")

AJUDANTE_GEMINI = "/home/hatch/workspace/custom-connectors/custom.gemini/bin/gemini.py"

SERVICOS = ["Corte de cabelo", "Barba", "Corte + barba", "Corte + sobrancelha", "Pezinho", "Sobrancelha", "Hidratação profunda", "Alisamento Americano"]
PRECOS = [40, 30, 70, 45, 10, 10, 30, 45]
DURACAO = ["45min", "30min", "1h", "45min", "15min", "15min", "30min", "30min"]

def limpar_hora(hora):
    """Tira palavras da hora e deixa só HH:MM. Exemplo: "As 13:00" vira "13:00"."""
    if not hora:
        return hora
    achado = re.search(r"(\d{1,2}):(\d{2})", str(hora))
    if achado:
        return f"{int(achado.group(1)):02d}:{achado.group(2)}"
    return hora

def dia_e_segunda(dia):
    """Diz se o dia é uma segunda-feira. Aceita "segunda" ou uma data DD/MM.
    Às segundas a barbearia está fechada."""
    if not dia:
        return False
    texto = str(dia).lower()
    if "segunda" in texto:
        return True
    achado = re.search(r"(\d{1,2})/(\d{1,2})", texto)
    if achado:
        try:
            data = date(2026, int(achado.group(2)), int(achado.group(1)))
            return data.weekday() == 0
        except ValueError:
            return False
    return False

def dia_e_sabado(dia):
    """Diz se o dia é um sábado. Aceita "sábado" ou uma data DD/MM.
    Aos sábados a barbearia não trabalha com agendamento, só por ordem de chegada."""
    if not dia:
        return False
    texto = str(dia).lower()
    if "sábado" in texto or "sabado" in texto:
        return True
    achado = re.search(r"(\d{1,2})/(\d{1,2})", texto)
    if achado:
        try:
            data = date(2026, int(achado.group(2)), int(achado.group(1)))
            return data.weekday() == 5
        except ValueError:
            return False
    return False

def carregar_agendamentos():
    """Lê o arquivo de agendamentos, se ele existir, e devolve a lista.
    Se não existir, devolve uma lista vazia."""
    if not os.path.exists(ARQUIVO_AGENDAMENTOS):
        return []
    with open(ARQUIVO_AGENDAMENTOS, "r", encoding="utf-8") as arquivo:
        return [linha.strip() for linha in arquivo if linha.strip()]

def salvar_agendamento(agendamento):
    """Guarda um agendamento no final do arquivo, numa linha nova."""
    with open(ARQUIVO_AGENDAMENTOS, "a", encoding="utf-8") as arquivo:
        arquivo.write(agendamento + "\n")

def entender_frase(frase):
    """Pede ao Gemini para entender a frase e devolve o JSON, ou None se falhar.
    Tenta até 3 vezes com a mesma frase, esperando um pouco entre as tentativas.
    Não tenta de novo se a chave estiver inválida (erro 400 ou 401)."""
    for tentativa in range(1, 4):
        try:
            resultado = subprocess.run(
                [sys.executable, AJUDANTE_GEMINI, "extract-booking", "--text", frase],
                capture_output=True, text=True, timeout=90,
            )
            texto = resultado.stdout.strip()
            dados = json.loads(texto)
        except Exception:
            dados = None

        if dados is not None and "error" not in dados:
            return dados

        # Erro 400 ou 401 é chave inválida: tentar de novo não ajuda
        if isinstance(dados, dict) and dados.get("error") in (400, 401):
            return None

        if tentativa < 3:
            print(f"Agente: a primeira tentativa falhou, tentando de novo ({tentativa}/3)...")
            time.sleep(3)

    return None

def main():
    horarios_ocupados = ["09:30", "10:30"]
    # Carrega os agendamentos guardados no arquivo, se houver
    agendamentos = carregar_agendamentos()
    # Marca como ocupados os horários que já estão no arquivo
    for agendamento in agendamentos:
        hora_guardada = limpar_hora(agendamento)
        if hora_guardada and hora_guardada not in horarios_ocupados:
            horarios_ocupados.append(hora_guardada)

    print("Olá! Sou o secretário virtual da WMC'S Barbearia.")
    print(f"Já tenho {len(agendamentos)} agendamento(s) guardado(s).")
    print("Pode escrever como você fala, por exemplo:")
    print("'Quero cortar o cabelo amanhã às 11:30, meu nome é Danilo'")
    print("Digite 'sair' para terminar.\n")

    while True:
        try:
            frase = input("Você: ")
        except EOFError:
            break
        if frase.lower() == "sair":
            break

        print("Agente: pensando...")
        # Encaminhar para atendimento humano: reclamação, cancelamento ou pedido de falar com uma pessoa
        texto_baixo = frase.lower()
        if any(palavra in texto_baixo for palavra in ["reclam", "cancelar", "falar com", "falar com o barbeiro", "atendente", "humano", "pessoa"]):
            print("\nAgente: entendi, vou passar você para o barbeiro no WhatsApp (34) 98427-0887.")
            continue

        dados = entender_frase(frase)

        if dados is None:
            print("\nAgente: não consegui falar com o Gemini agora. Tente de novo.")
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
        # Aos sábados não há agendamento, só por ordem de chegada
        while dia_e_sabado(dia):
            print("Agente: aos sábados não trabalhamos com agendamento, só por ordem de chegada.")
            dia = input("Agente: escolha outro dia para agendar (ex.: 18/12) ")
        # Às segundas a barbearia está fechada
        while dia_e_segunda(dia):
            print("Agente: às segundas-feiras a barbearia está fechada.")
            dia = input("Agente: escolha outro dia para agendar (ex.: 18/12) ")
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

        agendamento = f"{dia} às {hora} - {nome} - {servico} - R$ {preco},00"
        agendamentos.append(agendamento)
        # Guarda no arquivo, para não sumir quando o programa fechar
        salvar_agendamento(agendamento)

        outro = input("\nAgente: quer agendar outro horário? (sim/nao) ").lower()
        if outro != "sim":
            break

    print("\nAgendamentos do dia:")
    for agendamento in agendamentos:
        print(f"- {agendamento}")
    print(f"Total de agendamentos: {len(agendamentos)}")

if __name__ == "__main__":
    main()
