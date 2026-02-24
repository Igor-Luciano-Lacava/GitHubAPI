import requests 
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
    for evento in eventos: #for → cria um loop, ou seja, vai repetir algo para cada item da lista.
    #evento → variável temporária que guarda cada item da lista eventos.
    #in eventos → diz de onde tirar os itens, no caso da lista eventos.
    #: → tudo que vier abaixo e indentado faz parte do
        tipo = evento["type"] #guardando o valor das chaves "tipo" dentro da variável "tipo"
        repo = evento["repo"]["name"] #mesma coisa que em cima, mas se vermos no site de events de um perfil, vemos que a chave "repo" tem como valor outra chave chamada "name" dentro dela, que também tem outro valor. Com essa estrutura, acessamos o valor da chave dentro da chave e guardamos na var "repo"
        data = evento["created_at"]

        if tipo == "PushEvent": #se o tipo for "PushEvent", ele executa o código abaixo
            ref = evento["payload"]["ref"] #tamo guardando na variável "ref", o que tem dentro da chave "ref", que é um valor da chave "payload", que é um item dentro de "eventos"
            #dentro da chave "ref", temos o valor "refs/heads/main"
            branch = ref.split("/")[-1] #aqui então ele tá pegando o que tem dentro de ref, dividindo onde tem uma barra e transformando cada um em um item. Aí o [-1], tá pegando o ultimo item da lista, que é "main" e atribuindo a variavel "branch".
            #peguei como referencia o seguinte link: https://api.github.com/users/kamranahmedse/events
            print(f"[{data}] -> Fez push na branch '{branch}' em {repo}") #pega a data e mostra a branch e o repositório que fez esse push. O f avisa o python para colocar a variavel no meio da string

        