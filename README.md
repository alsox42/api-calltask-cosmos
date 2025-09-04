# CallTask Cosmos

API REST desenvolvida com Django e Django REST Framework.

## Configuração do Ambiente

1. Clone o repositório
2. Crie um ambiente virtual:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   # ou
   .\venv\Scripts\activate  # Windows
   ```
3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
4. Configure o arquivo `.env` com suas credenciais:
   ```
   DEBUG=True
   SECRET_KEY=sua_chave_secreta_aqui
   DB_NAME=seu_banco_de_dados
   DB_USER=seu_usuario
   DB_PASSWORD=sua_senha
   DB_HOST=localhost
   DB_PORT=5432
   ```
5. Execute as migrações:
   ```bash
   python manage.py migrate
   ```
6. Inicie o servidor de desenvolvimento:
   ```bash
   python manage.py runserver
   ```

## Estrutura do Projeto

- `calltask/`: Configurações principais do projeto
- `apps/`: Aplicações do projeto (a serem criadas)

## Tecnologias Utilizadas

- Django 5.0.2
- Django REST Framework 3.14.0
- PostgreSQL
- Python 3.x 