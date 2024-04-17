
import requests
colors = [ "red" , "orange" ,"green" ,"violet" , "blue" ,"yellow" ]

def color_list(list_color,n)->list:
    new_color = list_color.copy()
    tutu = []
    try:
        for color in range(0,n):
            tutu.append(new_color[color])
        return tutu
    except IndexError:
        print("Podaj prawidlowa wartosc n w zakresie wielksoci listy")


print(color_list(colors,13))
tekst = ("Korporacja (z łac. corpo – ciało, ratus – szczur; pol. ciało szczura) – "
         "organizacja, która pod przykrywką prowadzenia biznesu włada dzisiejszym światem. "
         "Wydawać się może utopijnym miejscem realizacji pasji zawodowych. "
         "W rzeczywistości jednak nie jest wcale tak kolorowo. "
         "Korporacja służy do wyzyskiwania człowieka w imię postępu. Rządzi w niej prawo dżungli.")

print(len(tekst))




print(tekst[tekst.index('(')+1:tekst.index(')')])
print(list(enumerate(colors)))
# response = requests.get("https://nonsa.pl/wiki/Korporacja")
# content = response.text
# print("zawaetosc strony ",content)