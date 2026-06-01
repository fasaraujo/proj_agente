from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.yfinance import YFinanceTools

from dotenv import load_dotenv
load_dotenv()

agente = Agent(
    model=Groq(id="llama-3.1-8b-instant"),
    tools=[YFinanceTools()],
    instructions=[
        "Você é um agente financeiro que captura cotações",
        "Sempre mostre os resultados da pesquisa em formato de uma TABELA"
        ],
    markdown=True,
)

try:
    agente.print_response("Qual a cotação atual da APPLE, NVIDIA e MICROSOFT? exiba somente o valor",stream=True)
except Exception as e:
    print(f"Algo deu errado -> {e}")
