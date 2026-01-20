#Passo-a-passo:
# Título
# input do chat
# a cada mensagem que o usuario enviou no chat
# pegar a pergunta e enviar para uma IA responder
# exibir a resposta da IA na tela

#Principais ferramentas para criação de sistemas:

#Streamlit -> Escolhido. Apenas com o Python cria o frontend
#Flask
#Django
#FastAPI

#IA: OpenAI, Gemini, Claude, Grok, Llama etc. -> Escolhida foi OpenAI

#para executar localmente: ir no terminal e executar: streamlit run - nome do arquivo - chatbot.py
# streamlit run Jornada - Python 2026/ Aula 4 - Criação de Chatbot com IA em Tempo Real/ chatbot.py

import streamlit as st
from openai import OpenAI

#modelo_IA = OpenAI(api_key="")

#st.session_state = cookie do navegador, serve para verificar se já havia uma conversa | cookie = lista que contém informações úteis;

if not "lista_mensagens" in st.session_state:
    st.session_state["lista_mensagens"] = []

st.write("# Chatbot do Pedro") # Markdown

texto_usuario = st.chat_input("Digite sua mensagem")

for mensagem in st.session_state["lista_mensagens"]:
    role = mensagem["role"]
    content = mensagem["content"]
    st.chat_message(role).write(content)


if texto_usuario: # colocando assim, o Python verifica se há um valor na variável, e só exibe na tela se o usuário digitar algo
    st.chat_message("user").write(texto_usuario) # posso colocar "user" -> ser humano / "assistant" -> robô
    mensagem_usuario = {"role": "user", "content": texto_usuario}
    st.session_state["lista_mensagens"].append(mensagem_usuario)

    resposta_ia = #modelo_IA.chat.completions.create(messages=st.session_state["lista_mensagens"], model="gpt-4o")
    print(resposta_ia)
    texto_resposta_ia = "Você perguntou: " + texto_usuario

    st.chat_message("assistant").write(texto_resposta_ia)
    mensagem_ia = {"role": "assistant", "content": texto_resposta_ia}
    st.session_state["lista_mensagens"].append(mensagem_ia)

    #Preciso adicionar depois: st.file_uploader("Selecione um arquivo")
