#variable scope= where a variable is visible and accessible
#scope resolutuion =(LEGB) Local-> Enclosed -> Global -> Built-in

#local
#def func1():
 #   a=1
  #  print(a)
#def func2():
 #   b=2
  #  print(b)

#func1()
#func2()

# see here a nd b are local variables and hence can not be used outside the function

#enclosed

#when function is inside a function
#def func1():
    #a=1
    #print(a)
    #def func2():
    # b=2
    # print(b)
    #func2()

#func1()

#global--- when variable is used in multiple functionns and defined globally
#def func1():
    
    #print(x)

#def func2():
    #print(x)

#x = 3

#func1()
#func2()
# this scope concept is like limits continuous diferentiable ki agar local nahi too enclosed nahi to globally  par pehle local ko priority then enclosed then global then built in

#built inn is just variables which are built in from built inn functions like time math etc



