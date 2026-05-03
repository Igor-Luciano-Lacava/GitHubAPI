import requests 
from datetime import datetime, timezone
from zoneinfo import ZoneInfo #biblio do python que sabe fusos reais do mundo

def formatar_data(data_str): #criando função e parametrizando ela para receber a string do "evento[created_at]" somente quando ela for chamada, e usaremos mais abaixo. Estamos avisando a função que ela vai receber um valor. 
    #Acima, a função ainda não tem valor, "data_str" é só um parametro sem valor para mostrarmos o que ele tem de fazer, e ela só vai receber valor na linha 'data = formatar_data(evento["created_at"])', recebendo o valor da chave "created_at", e ela já sabe o que fazer quando receber o valor pois estamos falando a ela nesse código abaixo. Quando for chamada, vai executar o que está escrito aqui, mas só na hora que ela for chamada e com valor que lhe for atribuído
    #ele substituirá o data_str aqui pelo valor que lhe for atribuído no momento que for chamado e fará os mesmos comandos. O nome do parâmetro é só um rótulo. data_str só existe ao definir a função. Tudo que colocarmos de valor ali na frente de formatar_data assume o lugar do data_str e vira o valor da função
    #Parâmetro = variável que vai receber o valor enviado quando a função for chamada. O valor de evento["created_at"] entra na função e passa a se chamar data_str
    data_utc = datetime.strptime(data_str, "%Y-%m-%dT%H:%M:%SZ") #datetime é a classe do modulo datetime que importamos, e strptime transforma texto em data. ela pega um texto (data_str) e converte para um objeto datetime, que é um tipo especial que o python entende como data e hora, diferente de texto, e atribui isso à var data_utc e atribui ao molde que está no fim
    data_utc = data_utc.replace(tzinfo=timezone.utc) #o programa entendeu qual horário e data é, mas não sabe o fuso. Aqui estamos dizendo a ele qual fuso que é
    #"replace()" cria uma nova copia do objeto e faz as alterações que tá dentro do parenteses. "tzinfo=timezone.utc" -> adiciona info de fuso UTC ao objeto
    data_brt = data_utc.astimezone(ZoneInfo("America/Sao_Paulo")) #astimezone converte de um fuso horário para outro, convertendo o data_utc para o fuso de São Paulo usando o ZoneInfo e guardando em data_brt
    return data_brt.strftime("%d/%m/%Y - %H:%M:%S BRT") #data_brt.strftime --> strftime converte um datatime (objeto) em string formatada. No parenteses, o molde que quero que apareça.
#return envia o valor formatado para quem a chamou. Se não tiver return, o data_brt não ia ter uma string formatada e ia permanecer com o datatime do strftime acima. 
#data_str, data_utc e data_brt são variáveis locais, não existem dentro da função. A variável "data" existe fora da função
#depois de toda essa função, quando colocamos data = formatar_data(evento["created_at"]), a var "data" vai receber toda essa string formatada, pois formatamos ela já definindo a função.
print("aplicativo de consulta de ultimas atividades de usuario no github")
username = input(str("Digite o nome do usuário que você quer fazer a pesquisa: "))

r = requests.get(f'https://api.github.com/users/{username}/events') #f diz pro python que tem variavel dentro

text = r.text  #mostrar o arquivo bruto em json
traduzido = r.json() #mostrar arquivo traduzido de json para o python
status = r.status_code #mostrar se a requisição deu certo ou nao

if status == 404: #se requisição não deu certo, mostra essa mensagem, se deu certo, vai pro else e mostra os textos
    print("Não foi possível completar requisição")
else:
    eventos = r.json() #variavel "eventos" ta guardando uma lista de eventos que vamos manipular, que é a tradução do json para python
    contagem = {} #"{}" cria um dicionario vazio e vamos contar quantas vezes cada frase se repete
   
    traducoes = {
        "published": "Publicada",
        "created": "Criada",
        "edited": "Editada",
        "deleted": "Deletada",
        "started": "Iniciada"
    } #traduções aqui, pois a api pegará palavras em inglês direto do site do perfil do usuário que desejarmos. Com esse dicionário criado acima, a palavra já vem traduzida em pt-br

    for evento in eventos: #for → cria um loop, ou seja, vai repetir algo para cada item da lista.
    #evento → variável temporária que guarda cada item da lista eventos.
    #in eventos → diz de onde tirar os itens, no caso da lista eventos.
    #: → tudo que vier abaixo e indentado faz parte do for
        tipo = evento["type"] #guardando o valor das chaves "tipo" dentro da variável "tipo"
        repo = evento["repo"]["name"] #mesma coisa que em cima, mas se vermos no site de events de um perfil, vemos que a chave "repo" tem como valor outra chave chamada "name" dentro dela, que também tem outro valor. Com essa estrutura, acessamos o valor da chave dentro da chave e guardamos na var "repo"
        data = formatar_data(evento["created_at"])
        if tipo == "PushEvent": #se o tipo for "PushEvent", ele executa o código abaixo
            ref = evento["payload"]["ref"] #tamo guardando na variável "ref", o que tem dentro da chave "ref", que é um valor da chave "payload", que é um item dentro de "eventos"
            #dentro da chave "ref", temos o valor "refs/heads/main"
            branch = ref.split("/")[-1] #aqui então ele tá pegando o que tem dentro de ref, dividindo onde tem uma barra e transformando cada um em um item. Aí o [-1], tá pegando o ultimo item da lista, que é "main" e atribuindo a variavel "branch".
            #peguei como referencia o seguinte link: https://api.github.com/users/kamranahmedse/events
            print(f"[{data}] -> Fez push na branch '{branch}' em {repo}") #pega a data e mostra a branch e o repositório que fez esse push. O f avisa o python para colocar a variavel no meio da string

        elif tipo == "WatchEvent":
           action = evento["payload"]["action"] #mesmo princípio do ref acima. Guarda na variável "action", o que tem dentro da chave "action", que é um valor da chave "payload", que é um item dentro de "eventos"

           if action == "started":
             print(f"[{data}] -> Deu estrela em {repo}") #se o valor da chave "actio " for "started", significa que o usuário deu estrela, e vai printar isso: quando foi dada e o repositório na tela

        elif tipo == "ReleaseEvent":
            action_original = evento["payload"]["action"] #estamos guardando dentro da variavel "action_original", o que tem dentro da chave "action", chave essa que é um valor dentro da chave "payload", dentro do item "evento". Esse é o que vem direto da api, e o que traduziremos criaremos a variavel abaixo "action"
            action = traducoes.get(action_original, action_original).capitalize() #capitalize() transforma a primeira letra em maiúscula. Estamos falando que vamos pegar com o get dentro do nosso dicionario "traducoes" que fizemos
            #nesse (action_original, action_original), o primeiro action_original vai ter seu valor traduzido em chave, então se seu valor é "published", isso vai ser traduzido em chave para procurar em nosso dicionario "traducoes" e retornar o valor da chave "published". Então estamos pegando o valor da variavel e transformando em chave.
            #no segundo action_original, quer dizer que se não existir alguma chave com aquele nome do valor, ele devolve o valor original da variavel, o valor da variavel antes de ser traduzido para chave e ser procurado no dicionario
            #Exemplo: valor "published". Isso vai virar chave e o get vai ver se tem chave com esse nome lá no dict "traducoes". Se tiver, ele retorna o valor da chave. Se não tiver, ele retorna o valor "published", valor esse da variavel "action_original"
            tag = evento["payload"]["release"]["tag_name"]
            print(f"[{data}] -> Release {tag} foi {action} em {repo}")

        elif tipo == "DeleteEvent":
            ref = evento["payload"]["ref"]
            ref_type = evento["payload"]["ref_type"] 
            print(f"[{data}] -> Deletou {ref_type} '{ref}' em {repo}")

        else: #se nenhum dos eventos anteriores entrar, ele mostra qual evento especifico foi, quando e qual repositório
           print(f"[{data}] -> {tipo} em {repo}")

                  
