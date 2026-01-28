# format specifiers ={value:flags} format a value based on what flags are inserted
#.(number)f= round to that many decimal places (fixed point)
#:(number)=allocate that many spaces
#:03= allocate and zero pad that many places
#:<=left justify
#:>= right justify
#:^ = centre align
#:+=use a plus sign to indicate positive value iska ye matlab nahi hai ki vo negative ke liye - nahi dikhayega dono ke liye same function hai to plus hi lagayenge if just sign be it plus or minus laga na ho
#:== place sign to the left most position
#: = insert a space before positive numbers
#:,= comma separator

price1= 3.134
price2=-987.34
price3=12.34

print(f"Price 1 is ${price1:.2f}")
#:.2f means it gives 2 decimal precision
print(f"Price 2 is ${price2:.3f}")
# this means number of fs ke rakhne ke liye wo 0 apne se laga lenge
print(f"price2 is ${price2:10}")
#this means colon laga ke jo bhi no likhoge utna length me vo value set hojayegi
#and agar usse bhi peeche 0 laga doge means 010 ab vo jiss jagah ko upar wale case me khali chord rahi thi vaha 0 lag jayenge
print(f"Price 2 is ${price2:010}")

print(f"hdfhsbdhfc {price2:<}")
# for left or right align dekhlena upar likha hua hai theory konsa kiskeliye hota hai
#for center align :^ hota hai
#:+ laga kar unka plus minus lag jata hai
#:, se thousand position (every) comma se separate hojati hai
#for eg 1,200  and 3,000 etc
#:,.2f means commas with every thousand position and .2f means two decimal point precision

#similarly +, .2f means plus sign denotion  , means per thousand commas and .2f means two decimal point precision

