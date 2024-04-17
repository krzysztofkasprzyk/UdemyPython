import os as os
import urllib.request
import urllib.request as url

# path to actuall folder of project
#data_dir = os.path.dirname(__file__)
data_dir= "/plik.txt"
print(data_dir)

pages = [

    { 'name': 'mobilo','url': 'http://www.mobilo24'},

    { 'name': 'nonexistent', 'url': 'http://abc.cde.fgh.ijk' },

    { 'name': 'kursy','url': 'http://www.kursyonline24'} ]
strona = "http://www.google.pl"

path =[]
for i in range(0,len(pages)):
    try:
       #file_name = "{}.html.{}".format(strona,strona)
        #print(file_name)
        # path = os.path.join(data_dir, file_name)
        path.append(data_dir + " " + pages[i]["name"] + ".html")
        urllib.request.urlretrieve(strona, data_dir)
    except:
        print("BLAD !!!")
        break
else:
    print("Wykonano Pomyslnie petle")

print(path)


