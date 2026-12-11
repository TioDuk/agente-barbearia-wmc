# Agente de Agendamento da WMC'S Barbearia

Projeto de estudo do Danilo Santana Ramalho, feito em 2026-12-11,
no curso da DIO "Agentes de IA do zero à prática".

## O problema
A agenda atual da barbearia, no Markey, pede o WhatsApp do cliente
antes de mostrar qualquer serviço, preço, barbeiro ou horário.

## A solução
Um agente em Python com LLM (Gemini) que conversa em linguagem natural,
mostra os serviços e os preços antes de pedir o WhatsApp,
não deixa marcar um horário ocupado e guarda todos os agendamentos do dia.

## Serviços da barbearia
- Corte de cabelo - 45min - R$ 40,00
- Barba - 30min - R$ 30,00
- Corte + barba - 1h - R$ 70,00
- Corte + sobrancelha - 45min - R$ 45,00
- Pezinho - 15min - R$ 10,00
- Sobrancelha - 15min - R$ 10,00
- Hidratação profunda - 30min - R$ 30,00
- Alisamento Americano - 30min - R$ 45,00

## Arquivos
- `agenda_barbearia.py` - agenda em Python, versões 1 a 5. Mostra serviços,
  bloqueia horários ocupados, pede WhatsApp, repete agendamentos e lista
  todos os agendamentos do dia.
- `agente_barbearia.py` - agente simulado, que entende o serviço por
  palavras-chave.
- `prompt_agente_barbearia.md` - prompt do agente: papel, tarefa,
  contexto, regras e formato da confirmação.
- `agente_barbearia_gemini.py` - agente com Gemini pela API, usando a
  variável de ambiente `GEMINI_API_KEY`.
- `agente_barbearia_completo.py` - versão completa. Usa a chave do Gemini
  guardada no conector, sem digitar a chave no terminal.
- `.env.example` - exemplo de configuração, sem chave de verdade.

## Como rodar a versão completa
```bash
python3 agente_barbearia_completo.py
```

Exemplo de conversa:
```
Você: só quero fazer a barba dia 18/12 às 13:30, meu nome é Ana
Agente: entendi, Barba - 30min - R$ 30,00
Agente: qual é o seu WhatsApp para confirmar?
Agendamento confirmado!
Ana, sua Barba está marcada para o dia 18/12 às 13:30.
Valor: R$ 30,00 - Duração: 30min
```

## Testes feitos em 2026-12-11
- "quero cortar o cabelo e fazer a barba amanhã às 11:30, meu nome é Danilo"
  → Corte + barba, amanhã, 11:30, Danilo. Horário livre.
- "só quero fazer a barba dia 18/12 às 13:30, meu nome é Ana"
  → Barba, 18/12, 13:30, Ana. Confirmado.
- "quero hidratação profunda amanhã às 09:30"
  → Hidratação profunda, amanhã, 09:30, nome não informado.
  09:30 já está ocupado, então o agente pede outro horário e o nome.

## Tecnologias
Python, `input`, lista, `for`, `if`, `while`, `in`, `.lower()`,
f-string, `append`, JSON, API do Gemini (modelo gemini-3.5-flash-lite,
plano free), prompt com papel, tarefa, contexto e formato.

## Segurança
A chave da API não está em nenhum arquivo do projeto.
Na versão completa, ela fica guardada no conector do Gemini
e nunca é mostrada no chat ou no código.
