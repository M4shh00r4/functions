""""

Syntax for a function =>
01. Defining:
def function_name(parameter1, parameter2 ....):
     #sme coding lines
     return output

02. Calling/Invoking Function
function_name(argument1, argument2 .....)


"""


def wishing(name, wish): #name and wish are called parameters
    message = f"{wish},{name}"
    return message 
naam = input("Enter a name:")
wish = input("wish here: ")
msg = wishing(naam,wish) #naam and wish are arguements and naam will replace name accordingly
print(msg)