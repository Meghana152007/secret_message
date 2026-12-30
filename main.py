# secrete message encyption
name=input("Enter your name: ")
message=input("Enter your message: ")
# string operations
print("Your name is: ",name)
print("Your message is: ",message)
print("your name is: ",name.upper())
print("your message is: ",message.upper())
print("your name is: ",name.lower())
print("your message is: ",message.lower())
print("length of your message is: ",len(message))
print("capitalize your message is: ",message.capitalize())
print("title your message is: ",message.title())
secrete_message=message.replace(" ","*")
secrete_message=secrete_message.replace("a","@")
secrete_message=secrete_message[::-1]
print("your secrete message is: ",secrete_message)