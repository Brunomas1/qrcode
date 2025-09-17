# Gerador de QR Code

Um aplicativo web desenvolvido em Flask para geração de códigos QR de diferentes tipos, incluindo texto, links, credenciais Wi-Fi e imagens temporárias.

## 🚀 Funcionalidades

- **Geração de QR Code para Texto/Link**: Converta qualquer texto ou URL em um QR Code rapidamente.
- **Conexão Wi-Fi por QR Code**: Gere códigos QR para conexão automática em redes Wi-Fi.
- **Compartilhamento de Imagens Temporárias**: Envie imagens que ficam disponíveis por 10 minutos através de um QR Code.
- **Interface Responsiva**: Design que se adapta a diferentes tamanhos de tela.
- **Tema Claro/Escuro**: Alternância entre modos de cor para melhor conforto visual.
- **Suporte a Múltiplos Idiomas**: Disponível em Português, Inglês e Espanhol.
- **Download dos QR Codes**: Baixe os códigos QR gerados em formato PNG.

## 🛠️ Tecnologias Utilizadas

- **Backend**: Python com Flask
- **Frontend**: HTML5, CSS3 e JavaScript puro
- **Bibliotecas**:
  - `qrcode` para geração dos códigos QR
  - `Pillow` para processamento de imagens
  - `Flask-Babel` para internacionalização
  - `uuid` para geração de identificadores únicos

## 🚀 Como Executar

### Pré-requisitos

- Python 3.7 ou superior
- pip (gerenciador de pacotes do Python)

### Instalação

1. Clone o repositório:
   ```bash
   git clone [URL_DO_REPOSITÓRIO]
   cd qrcode_flask
   ```

2. Crie e ative um ambiente virtual (recomendado):
   ```bash
   python -m venv venv
   .\venv\Scripts\activate  # No Windows
   ```

3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

4. Execute o aplicativo:
   ```bash
   python app.py
   ```

5. Acesse o aplicativo no navegador:
   ```
   http://localhost:5000
   ```

## 📝 Como Usar

1. **Texto/Link**:
   - Selecione a aba "Texto / Link"
   - Insira o texto ou URL desejado
   - Clique em "Gerar QR Code"

2. **Wi-Fi**:
   - Selecione a aba "Wi-Fi"
   - Preencha o nome da rede (SSID) e senha
   - Selecione o tipo de segurança
   - Clique em "Gerar QR Code"

3. **Imagem Temporária**:
   - Selecione a aba "Imagem Temporária"
   - Faça o upload de uma imagem (até 2MB)
   - A imagem ficará disponível por 10 minutos
   - Clique em "Gerar QR Code"

## 🌍 Internacionalização

O aplicativo suporta os seguintes idiomas:
- Português (Brasil) - pt_BR
- Inglês - en
- Espanhol - es

O idioma é detectado automaticamente com base nas configurações do navegador.

## 📄 Licença

Este projeto está licenciado sob a licença MIT - veja o arquivo [LICENSE](LICENSE) para detalhes.

## 📝 Notas

- As imagens enviadas são armazenadas temporariamente no servidor e são automaticamente removidas após 10 minutos.
- O tamanho máximo de upload de arquivo é limitado a 2MB.
- Para produção, recomenda-se configurar um servidor WSGI como Gunicorn ou uWSGI.
