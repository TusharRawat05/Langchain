from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv

load_dotenv()

chatModel=ChatAnthropic(model='claude-2')
result=chatModel.invoke("what is commman name in india")

print(result.content)
