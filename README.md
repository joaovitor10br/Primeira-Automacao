🤖 YouTube Auto Player (RPA com PyAutoGUI)

Automação simples feita em Python que abre o navegador, acessa o YouTube, pesquisa um canal/vídeo e inicia a reprodução automaticamente.

Projeto ideal para aprendizado de RPA (Robotic Process Automation) com Python.

📌 Sobre o projeto

Este projeto utiliza a biblioteca PyAutoGUI para automatizar interações com o sistema operacional simulando teclado e mouse.

O script executa automaticamente o fluxo:

Abre o menu iniciar
Abre o navegador Brave
Acessa o YouTube
Pesquisa por um termo (ex: Ei Nerd)
Clica no primeiro vídeo encontrado
Inicia a reprodução 🎬

Tudo isso sem intervenção do usuário.

🎯 Objetivo

Este projeto foi criado com fins educacionais para praticar:

Automação de tarefas repetitivas
Automação de interface gráfica (GUI automation)
Uso da biblioteca PyAutoGUI
Conceitos iniciais de RPA com Python
🧠 Tecnologias utilizadas
Python 3
PyAutoGUI
Time (biblioteca padrão)
📂 Estrutura do projeto
📁 projeto
 ├── app.py
 └── pyautogui_position.py
🔹 app.py

Script principal responsável por executar a automação completa.

🔹 pyautogui_position.py

Ferramenta auxiliar para descobrir a posição do mouse na tela.
Usado para capturar coordenadas de cliques.

⚙️ Pré-requisitos

Antes de executar, você precisa ter instalado:

Python 3 instalado
Pip instalado

Instale a biblioteca necessária:

pip install pyautogui
▶️ Como executar
1️⃣ Descobrir posições da tela (caso queira adaptar)

Execute:

python pyautogui_position.py

Após rodar o script:

Você terá 5 segundos para posicionar o mouse
O terminal mostrará as coordenadas do cursor

Use essas coordenadas dentro do app.py para adaptar ao seu monitor.

2️⃣ Executar a automação
python app.py

⚠️ Importante:

Não mexa no mouse/teclado enquanto o script estiver rodando
A automação depende das posições da tela
🖥️ Como funciona a automação

O script executa os seguintes comandos:

pa.press('win')        # abre menu iniciar
pa.write("brave")      # busca navegador
pa.press('ENTER')

pa.write("youtube.com")
pa.press('ENTER')

pa.click(x=495, y=143)  # barra de pesquisa
pa.write("ei nerd")
pa.press('ENTER')

pa.click(x=513, y=589)  # primeiro vídeo
pa.press('ENTER')
⚠️ Observações importantes

Este projeto depende de:

Resolução da tela
Escala do sistema (zoom)
Posição dos elementos na tela
Sistema operacional (feito para Linux)

Se algo não funcionar, basta recapturar as coordenadas com o script auxiliar.

💡 Possíveis melhorias futuras
Tornar compatível com qualquer navegador
Detectar imagens na tela ao invés de usar coordenadas fixas
Criar interface gráfica
Permitir escolha do vídeo/canal via input
Criar versão com Selenium (automação web real)
📜 Licença

Projeto livre para estudo e aprendizado 😄