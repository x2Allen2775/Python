#indexing=accessing elements of a sequence using [] (indexing operator)
#[start:end:step]

#foir eg
creditno="1234=5678-9012-3456"
#print(creditno[0])
#print(creditno[0:4])

# starting is inclusive of 0 means for starting no the starting counting starts from 0 whike for the end the counting starts from 1
#for eg
#print(creditno[0:4])
#print(creditno[5:9])
# python know if you write  :4 means 0 to 4 and 4:  means 4 to last no
#print(creditno[5:])
#we can use negative indexing to find the charcter from positions starting from right..
#for eg
#print(creditno[-1])

# step means to take every no of digits means if::2 means every 2 position digit will be slected
#for eg
#print(creditno[::2])


#now lets make it do to print last 4 digits of the credit

lastdig=creditno[15:19]
#print (f"XXXX-XXXX-XXXX-{lastdig}")
# if we use -1 in step we can reverse the whole string
creditrev=creditno[::-1]
print(creditrev)