from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.yfinance import YFinanceTools

from dotenv import load_dotenv
load_dotenv()

agente = Agent(
    model=Groq(id="llama-3.1-8b-instant"),
    tools=[YFinanceTools()],
    instructions=[
        "Você é um assistente financeiro.",
        "SEMPRE apresente os valores numéricos em uma TABELA",
    ],
    markdown=True,
)

try:
    agente.print_response("Qual a cotação atual da APPLE, NVIDIA e MICROSOFT? exiba somente o valor")
except Exception as e:
    print(f"Algo deu errado -> {e}")
