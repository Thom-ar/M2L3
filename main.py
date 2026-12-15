from flask import Flask
import random

app = Flask(__name__)
facts_list = ["A maioria das pessoas que sofre de dependência tecnológica sente um forte estresse quando fica fora da área de cobertura de rede ou não pode usar seus dispositivos.", "De acordo com um estudo realizado em 2018, mais de 50% das pessoas entre 18 e 34 anos se consideram dependentes de seus smartphones.", "O estudo da dependência tecnológica é uma das áreas mais relevantes da pesquisa científica moderna", "A dependência tecnológica pode levar a problemas de saúde mental, como ansiedade, depressão e isolamento social.", "O uso excessivo de tecnologia pode afetar negativamente a qualidade do sono e o desempenho acadêmico ou profissional.", "A dependência tecnológica é um fenômeno global que afeta pessoas de todas as idades e origens.", "O vício em tecnologia pode ser comparado a outros tipos de vício, como o vício em drogas ou álcool.", "A conscientização sobre os riscos da dependência tecnológica é fundamental para promover hábitos saudáveis no uso da tecnologia."]


@app.route("/")
def facts():
    return '''<p>Página Inicial</p>
              <a href="/facts">Veja um fato aleatório!</a>
'''


@app.route("/facts")
def facts_list_route():
    return f'<p>{random.choice(facts_list)}</p>'


@app.route("/facts/fatos_engracados")
def funny_facts():
    funny_facts_list = ["Os humanos são os únicos animais que se sentem envergonhados de suas partes íntimas.", "A maioria das pessoas que sofre de dependência tecnológica sente um forte estresse quando fica fora da área de cobertura de rede ou não pode usar seus dispositivos.", "De acordo com um estudo realizado em 2018, mais de 50% das pessoas entre 18 e 34 anos se consideram dependentes de seus smartphones."]
    return f'<p>{random.choice(funny_facts_list)}</p>'


app.run(debug=True)
