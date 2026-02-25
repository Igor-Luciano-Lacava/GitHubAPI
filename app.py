import requests 
from datetime import datetime, timezone
from zoneinfo import ZoneInfo  # Biblioteca que conhece fusos horários reais do mundo

# Função para formatar datas da API do GitHub para o padrão brasileiro
def formatar_data(data_str): 
    # data_str é o parâmetro que receberá o valor de evento["created_at"] quando chamarmos a função
    # Parâmetro: uma variável temporária que existe apenas dentro da função e representa o valor que será enviado

    # Converte a string da API (ex: "2026-02-18T19:33:22Z") para um objeto datetime
    data_utc = datetime.strptime(data_str, "%Y-%m-%dT%H:%M:%SZ")

    # Adiciona a informação de fuso horário UTC
    # replace() cria uma nova cópia do objeto datetime com a alteração do fuso
    data_utc = data_utc.replace(tzinfo=timezone.utc)

    # Converte o horário de UTC para o fuso de São Paulo (BRT)
    data_brt = data_utc.astimezone(ZoneInfo("America/Sao_Paulo"))

    # Transforma o datetime em string formatada no padrão brasileiro
    # %d = dia, %m = mês, %Y = ano, %H = hora, %M = minuto, %S = segundo
    # return envia essa string de volta para quem chamou a função
    return data_brt.strftime("%d/%m/%Y - %H:%M:%S BRT")

print("aplicativo de consulta de ultimas atividades de usuario no github")
username = input(str("Digite o nome do usuário que você quer fazer a pesquisa: "))

# Faz a requisição para a API do GitHub
r = requests.get(f'https://api.github.com/users/{username}/events')  # f-string insere a variável username na URL

text = r.text  # Guarda o JSON bruto como string
traduzido = r.json()  # Converte o JSON em lista/dicionário Python
status = r.status_code  # Código HTTP da resposta (200 = ok, 404 = não encontrado...)

# Verifica se a requisição falhou
if status == 404: 
    print("Não foi possível completar requisição")
else:
    eventos = r.json()  # Lista de eventos do usuário
    contagem = {}  # Dicionário vazio para contagem de eventos (opcional)

    # Dicionário para traduzir ações da API do inglês para português
    traducoes = {
        "published": "Publicada",
        "created": "Criada",
        "edited": "Editada",
        "deleted": "Deletada",
        "started": "Iniciada"
    }

    # Loop que percorre todos os eventos
    for evento in eventos:
        tipo = evento["type"]  # Tipo de evento (PushEvent, WatchEvent, etc.)
        repo = evento["repo"]["name"]  # Nome do repositório relacionado ao evento
        data = formatar_data(evento["created_at"])  # Formata a data usando a função

        # -------------------
        # Verifica o tipo de evento e imprime informações específicas
        # -------------------
        if tipo == "PushEvent":  # Usuário fez push em uma branch
            ref = evento["payload"]["ref"]  # Caminho completo da branch
            branch = ref.split("/")[-1]  # Pega só o nome da branch
            print(f"[{data}] -> Fez push na branch '{branch}' em {repo}")

        elif tipo == "WatchEvent":  # Usuário deu estrela em um repositório
            action = evento["payload"]["action"]
            if action == "started":
                print(f"[{data}] -> Deu estrela em {repo}")

        elif tipo == "ReleaseEvent":  # Usuário fez um release
            action_original = evento["payload"]["action"]  # Ação original da API (em inglês)
            action = traducoes.get(action_original, action_original).capitalize()  
            # traduz a ação usando o dicionário; se não existir, mantém o valor original
            tag = evento["payload"]["release"]["tag_name"]  # Nome da tag do release
            print(f"[{data}] -> Release {tag} foi {action} em {repo}")

        elif tipo == "DeleteEvent":  # Usuário deletou algo
            ref = evento["payload"]["ref"]  # Nome da branch ou tag deletada
            ref_type = evento["payload"]["ref_type"]  # Tipo (branch ou tag)
            print(f"[{data}] -> Deletou {ref_type} '{ref}' em {repo}")

        else:  # Qualquer outro evento
            print(f"[{data}] -> {tipo} em {repo}")
