import datetime
import time
name=input("Welcome Enter your name\n")

present= datetime.datetime.now().hour
print("Welcome to Ai Chatbot")
print("You can ask me basic quitions Type 'by' to exit chatbot")

if 5 <= present <= 11:
      print("Good morning ",name)
elif 11 <= present <= 17:
      print("Good afternoon ",name)
elif 17 <= present <= 20:
      print("Good afternoon ",name)
else:
      print("Goodnight",name)
# chatbot cretion

responses={
      "hello": "how can I help you",
      "how are you": "Iam fine Thank You",
      "who are you": "Iam Ai chatbot",
      "motivate me" :"keep going every but to makes you batter developer", # Corrected key
}
def getResponseofBot(userQuetion):
      userQuetion= userQuetion.lower()
      for eachKey in responses:
           if eachKey in userQuetion:
                return responses[eachKey]
      return "its not exit"
           
# Take user input
while True:
      userInput= input("please ask your quetions\n")
      reply= getResponseofBot(userInput)
      print("Bot response",reply)

      if 'bye' in userInput.lower():
          break