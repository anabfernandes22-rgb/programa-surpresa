import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Aceitas?", page_icon="❤️")

# Deixa o fundo da página rosa e esconde a barra padrão do Streamlit
st.markdown(
    """
    <style>
    .stApp {
        background-color: #ffc8dd;
    }
    header {visibility: hidden;}
    </style>
    """,
    unsafe_allow_html=True
)

# Cria a tela interativa com o botão "Não" que foge no PC e no Celular
html_code = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<link href="https://googleapis.com" rel="stylesheet">
<style>
  body {
    background-color: #ffc8dd;
    font-family: 'Montserrat', sans-serif;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    height: 85vh;
    margin: 0;
    overflow: hidden;
    text-align: center;
  }
  h1 {
    color: #590d22;
    font-size: 28px;
    margin-bottom: 40px;
    padding: 0 15px;
  }
  .buttons {
    display: flex;
    gap: 20px;
    justify-content: center;
    align-items: center;
  }
  button {
    background-color: #ffb3c1;
    color: #590d22;
    border: 3px outset #ff8fa3;
    border-radius: 8px;
    font-family: 'Montserrat', sans-serif;
    font-weight: bold;
    cursor: pointer;
    box-shadow: 2px 2px 5px rgba(0,0,0,0.1);
  }
  #btn-sim {
    font-size: 20px;
    padding: 12px 30px;
  }
  #btn-nao {
    font-size: 14px;
    padding: 10px 20px;
    transition: 0.15s ease;
  }
  #mensagem {
    display: none;
    color: #590d22;
    font-size: 26px;
    margin-top: 20px;
    padding: 20px;
    background-color: #ffb3c1;
    border-radius: 15px;
    border: 3px solid #ff8fa3;
  }
</style>
</head>
<body>

  <h1 id="pergunta">Você gosta de mim?</h1>

  <div class="buttons" id="area-botoes">
    <button id="btn-sim" onclick="aceitou()">Sim</button>
    <button id="btn-nao" onmouseover="fugir()" ontouchstart="fugir()" onclick="fugir()">Não</button>
  </div>

  <div id="mensagem">
    Meu amor,<br><br>Eu amo muito você, Clara. ❤️
  </div>

  <script>
    function fugir() {
      const btn = document.getElementById('btn-nao');
      btn.style.position = 'fixed';
      
      const maxX = window.innerWidth - btn.offsetWidth - 20;
      const maxY = window.innerHeight - btn.offsetHeight - 20;
      
      const randomX = Math.max(10, Math.floor(Math.random() * maxX));
      const randomY = Math.max(10, Math.floor(Math.random() * maxY));
      
      btn.style.left = randomX + 'px';
      btn.style.top = randomY + 'px';
    }

    function aceitou() {
      document.getElementById('pergunta').style.display = 'none';
      document.getElementById('area-botoes').style.display = 'none';
      document.getElementById('mensagem').style.display = 'block';
    }
  </script>

</body>
</html>
"""

components.html(html_code, height=600)

