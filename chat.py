from langchain_core.messages import HumanMessage,SystemMessage,AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()

model="gemini-2.0-flash-lite"
chatMod=ChatGoogleGenerativeAI(model=model)
chats=[]
while True:
    user=input("Prompt :")
    if(user.lower()=='exit'):
        break
    chats.append(HumanMessage(user))
    resAI=chatMod.invoke(chats).content
    print(resAI)
    chats.append(resAI)
    