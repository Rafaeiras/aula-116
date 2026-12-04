# importando os módulos da biblioteca flask
from flask import Flask , render_template, request

# criando a instância da classe Flask, fornecendo a palavra-chave __name__ como argumento
app = Flask(__name__)

# escreva as rotas usando funções de decorador
# rota padrão ou 'URL'
@app.route("/index")
def home():
    nome = "Goldem" # escreva seu nome
    origem = "Reino Unido" # escreva sua idade
    return render_template('index.html' , nome = nome , origem = origem)

# defina a rota para a página do pai
@app.route("/basset")
def basset():
    nome = "Basset" # escreva seu nome
    origem = "Franca" # escreva sua idade
    return render_template('basset.html' , nome = nome , origem = origem)

# defina a rota para a página da mãe
@app.route("/rottweiler")
def rottweiler():
    nome = "Rottweiler" # escreva seu nome
    origem = "Alemanha" # escreva sua idade
    return render_template('rottweiler.html' , nome = nome , origem = origem)

# defina a rota para a página do amigo
@app.route("/shihtzu")
def shihtzu():
    nome = "Shihtzu" # escreva seu nome
    origem = "China" # escreva sua idade
    return render_template('shihtzu.html' , nome = nome , origem = origem)

# adicione outras rotas, se você quiser

# execute o arquivo
if __name__  ==  '__main__':
    app.run(debug=True)
