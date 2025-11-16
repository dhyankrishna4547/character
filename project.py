#get acharater from the user
char_input=input("enter a character:")

#check if the input is a single character
if len(char_input)==1:
    #get the ascit value using ord()
    ascii_value=ord (char_input)
    print(f"the ascit value of '{char_input}' is :{ascii_value}")
else:
    print("please enter only a single character.")