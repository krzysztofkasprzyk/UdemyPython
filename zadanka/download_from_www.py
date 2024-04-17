import os as os
import urllib.request
import urllib.request as url

# path to actuall folder of project
#data_dir = os.path.dirname(__file__)
data_dir= "C:/Users/kiira/PycharmProjects/pythonProject/UdemyPython/"
print(data_dir)

pages = [

    { 'name': 'mobilo','url': 'http://www.mobilo24.eu/'},

    { 'name': 'nonexistent', 'url': 'http://www.google.com/' },

    { 'name': 'kursy','url': 'http://www.kursyonline24.eu/'} ]
strona = "http://www.google.pl"

path =[]
print(len(pages))
for i in range(0,len(pages)):
    try:

        path.append(data_dir+pages[i]["name"] + ".html")
        urllib.request.urlretrieve(pages[i]["url"], path[i])
    except:
        print(pages[i]["url"])
        print(path[i])
        print("BLAD !!!")
        break
else:
    print("Wykonano Pomyslnie petle")




