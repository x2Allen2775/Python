#keyword arguments = an argumnet preceded by an identifier
# helps with readability
#order of aarguments doesnt matter

def hello(greeting, title, first, last):
    print(f"{greeting} {title}{first} {last}")

hello("hello", "mr.", "bitchless", "nigga" )
# keyword and positional are same but keyword are ones we define too that mr is title etc
#for eg

def hello(greeting, title, first, last):
    print(f"{greeting} {title}{first} {last}")

hello("hello", title= "mr.",first= "bitchless", last="nigga" )
#and also positional are written first not after keyword
#and just like  the above example there can be mixing of keywor and positional but position comes first always

#end=" " we used in the print is also a built in argument 
#similarly sep for eg

print("1", "2", "3", "4", sep="-")