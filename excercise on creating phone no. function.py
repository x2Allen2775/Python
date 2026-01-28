def getphone(country, area, first, last):
    return f"{country}-{area}-{first}-{last}"

phonenum= getphone(country=1, area=123, first=456, last=7890)
print(phonenum)