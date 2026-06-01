from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.tavily import TavilyTools

from dotenv import load_dotenv
load_dotenv()

arnaAgent = Agent(
    model = Groq(id="llama-3.1-8b-instant"),
    tools = [TavilyTools()],
    debug_mode = True
)

arnaAgent.print_response("Utilize suas tools e veja qual a temperatura em campo grande")

