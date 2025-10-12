from langchain_core.messages import HumanMessage,SystemMessage,AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os
import secrets
import string
load_dotenv()

model="gemini-2.0-flash-lite"
chatMod=ChatGoogleGenerativeAI(model=model)

context="You're a genius llm across every domain ." # Default context of AI
chats=[SystemMessage(context)]

context=input("Add context to AI : ") # Allows user to set the context of AI
if(not(context.isspace)):
    chats=[SystemMessage(context)]

file = ''.join(secrets.choice(string.ascii_letters + string.digits) for _ in range(9)) # Random File Name

fileName = os.path.join("chats", f"New_{file}.md")
os.makedirs(os.path.dirname(fileName), exist_ok=True)

with open(fileName,"w",encoding="utf-8") as fs:
    fs.write(f"# New chat : {file} \n")

try:
    while True:
        user=input("User :")
        if(user.lower()=='exit'):
            with open(fileName,"a",encoding="utf-8") as fs:     
                fs.write(f"\n ## End of the chat \n")
            break
        chats.append(HumanMessage(user))
        resAI=chatMod.invoke(chats).content
        chats.append(resAI)
        print(resAI)
        with open(fileName,"a",encoding="utf-8") as fs:     
            fs.write(f"### >> {user} \n\n {resAI} \n")  

                        
except Exception as error:
    print(f"Unexpected error - {error}")
    
