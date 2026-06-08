[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/MicrosoftDocs/mslearn-advanced-copilot)

# Apply advanced GitHub Copilot techniques
Discover new ways to leverage advanced GitHub Copilot techniques within a Python repository to implement an interactive HTML form and an Application Programming Interface (API) endpoint. 
Gain more practical experience by using this repository that contains a Python Web Application that hosts a Travel Weather API.

[![Powered by Awesome Copilot](https://img.shields.io/badge/Powered_by-Awesome_Copilot-blue?logo=githubcopilot)](https://aka.ms/awesome-github-copilot)

## Requirements

1. Enable your [GitHub Copilot service](https://github.com/github-copilot/signup)
1. Open [this repository with Codespaces](https://codespaces.new/MicrosoftDocs/mslearn-copilot-codespaces-python)

## Quick Start

- **Prerequisites:** Python 3.10 or newer, `git`.
- **Create and activate a virtual environment:**

```bash
python -m venv .venv
source .venv/bin/activate  # Linux / macOS
# On Windows (PowerShell): .\.venv\Scripts\Activate.ps1
```

- **Install dependencies:**

```bash
pip install -r requirements.txt
```

- **Run the application (Development):**

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

- **Open the API docs:** visit `http://localhost:8000/docs` in your browser.

- **Run the test suite:**

```bash
pytest -q
```

- **Files to check:** the app entry point is [main.py](main.py#L1-L120) and tests are in [test_main.py](test_main.py#L1-L40).

If you are running inside Codespaces or the provided devcontainer, the forwarded port for `8000` will expose the running app in the browser.

## Before Commit

Antes de abrir um Pull Request ou fazer um commit importante, execute estas verificações rápidas locais para garantir qualidade e evitar quebras na CI:

- **Ativar o ambiente virtual** (se ainda não estiver ativo):

```bash
source .venv/bin/activate
```

- **Rodar a suíte de testes:**

```bash
python -m pytest -q
```

- **Verificar a API localmente (opcional):** subir o servidor e abrir `/docs` para confirmar endpoints:

```bash
uvicorn main:app --reload --host 127.0.0.1 --port 8000
# depois abra http://127.0.0.1:8000/docs
```

- **Atualizar OpenAPI (se você alterou rotas):** ao importar `main.py` o arquivo `./.well-known/openapi.json` é gerado automaticamente; confirme a presença do arquivo ou abra `/docs` para forçar a geração.

- **Estágio e commit:**

```bash
git add -A
git commit -m "Descreva resumidamente a mudança"
git push origin <sua-branch>
```

Se você usa ferramentas adicionais (formatador `black`, linters, hooks), execute-as antes de commitar.

## 💪🏽 Exercise
The current API is not exposing country/{country} which needs to be implemented to list cities. The route should allow only GET HTTP requests with a JSON response providing information from the historical high and low for that country, city, and given month.

As with any implementation, this addition should include at least one test function to work with the pytest runner and test framework. 

### 🛠 Step 1: Add a new route 
On our first exercise we will create a new route in our API. Go to the main.py file, and by using the inline chat with the following command `ctrl` + `i` (on Windows) or  `cmd` + `i`(on Mac) ask GitHub Copilot to help you create a new API that shows you the cities of a country. 

`> Create a new route that exposes the cities of a country.`


This prompt should give you something similar like this:


```python
# Create a new route that exposes the cities of a country:
@app.get('/countries/{country}')
def cities(country: str):
    return list(data[country].keys())

```
Note: Try your new route and refine your prompt until the result is as desired.

### 🔎 Step 2: Create a test
Now that you have created a new route, let's create a test with Copilot Chat for this route that uses Spain as the country. Remember to select your code and ask Copilot Chat to help you with this specific API that we just have created.

`> /tests help me to create a new test for this route that uses Spain as the country.`

![Copilot Chat image example](./images/ideascopilot.png)


Once Copilot has helped you to create your test, try it. If this is not functioning as expected, feel free to share those details with Copilot in the chat. For example:

`> This test is not quite right, it is not including cities that doesn't exist. Only Seville is part of the API.`


It should give you another solution. Keep trying until you achieve the desired result.

### 🐍 Step 3: Use an agent to write the project
During this step we will be using an agent (workspace) to write the project documentation on how to run this project. In the GitHub Copilot Chat, we will try the following prompt:

`> @workspace help me to use an agent to write the project documentation on how to run it .`

Finally, verify the new endpoint is working by trying it out by going to the `/docs` endpoint and confirming that the endpoint shows up.


🚀 Congratulations, through the exercise, you haven't only used copilot to generate code but also done it in an interactive and fun way! You can use GitHub Copilot to not only generate code, but write documentation, test your applications and more.



# Legal Notices

Microsoft and any contributors grant you a license to the Microsoft documentation and other content
in this repository under the [Creative Commons Attribution 4.0 International Public License](https://creativecommons.org/licenses/by/4.0/legalcode),
see the [LICENSE](LICENSE) file, and grant you a license to any code in the repository under the [MIT License](https://opensource.org/licenses/MIT), see the
[LICENSE-CODE](LICENSE-CODE) file.

Microsoft, Windows, Microsoft Azure and/or other Microsoft products and services referenced in the documentation
may be either trademarks or registered trademarks of Microsoft in the United States and/or other countries.
The licenses for this project do not grant you rights to use any Microsoft names, logos, or trademarks.
Microsoft's general trademark guidelines can be found at http://go.microsoft.com/fwlink/?LinkID=254653.

Privacy information can be found at https://privacy.microsoft.com/en-us/

Microsoft and any contributors reserve all other rights, whether under their respective copyrights, patents,
or trademarks, whether by implication, estoppel or otherwise.
