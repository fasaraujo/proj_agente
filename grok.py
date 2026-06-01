from agno.models.groq import Groq
from agno.models.message import Message
from agno.agent import Agent

from dotenv import load_dotenv
load_dotenv()

model = Groq(id="llama-3.1-8b-instant")

agent = Agent(model=model, markdown=True)

agent.print_response("Olá meu nome é Francisco")

"""
msg = Message(
    role = "user",
    content = [{"type":"text","text":"Olá meu nome é Francisco"}]
)

response = model.invoke([msg])

"""