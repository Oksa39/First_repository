from smartphone import Smartphone

catalog = [
    Smartphone("Nokia", "3210", "+79215698520"),
    Smartphone("Samsung", "Galaxy S", "+79532014565"),
    Smartphone("Infinix", "x6882", "+79852412369"),
    Smartphone("iPhone", "17", "+79312589742"),
    Smartphone("Poco", "x5Pro", "+79856321486")
]

for smartphone in catalog:
    print(f"{smartphone.brand} - {smartphone.model} - {smartphone.phone_number}")