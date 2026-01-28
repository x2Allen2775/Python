# how to connect to an API using python

#for eg we will conncet to pokemon API


import requests
#to import request module for requesting from apis

baseurl="https://pokeapi.co/api/v2/"


def getpokemoninfo(name):
    url=f"{baseurl}/pokemon/{name}"
    response=requests.get(url)  #it will return a response object
    if response.status_code==200: #200 is the code for ok just like 404 is the code for not found
        pokemondata=response.json() #to retrieve the key value pair dictionary as it converts to python format
        return pokemondata
    else:
        print(f"Failed to retrieve data {response.status_code}")

pokemonname=input("Write the name of the pokemon: ")
pokemoninfo=getpokemoninfo(pokemonname)



if pokemoninfo: # means if pokemoninfo exists
    print(f"Name: {pokemoninfo["name"]}")
    print(f"ID: {pokemoninfo["id"]}")
    print(f"Height: {pokemoninfo["height"]}")
    print(f"Weight: {pokemoninfo["weight"]}")