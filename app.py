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

    print(traduzido)
eventos = r.json() #variavel "eventos" ta guardando uma lista de eventos que vamos manipular, que é a tradução do json para python
contagem = {} #"{}" cria um dicionario vazio e vamos contar quantas vezes cada frase se repete
for evento in eventos: #for → cria um loop, ou seja, vai repetir algo para cada item da lista.
#evento → variável temporária que guarda cada item da lista eventos.
#in eventos → diz de onde tirar os itens, no caso da lista eventos.
#: → tudo que vier abaixo e indentado faz parte do
    print(evento)