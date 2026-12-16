from address import Address
from mailing import Mailing

to_address = Address(index = "160010", city = "Вологда", street = "Мира", house = "12", apartment = "36")
from_address = Address(index = "19000", city =  "Москва", street =  "Никольская", house = "25", apartment =  "48 ")

Mailing = Mailing(to_address = to_address, from_address = from_address, cost = 450.0, track = 125689)

track_info = f"Отправление {Mailing.track}"
from_info = f" из {from_address.index} {from_address.city} {from_address.street} {from_address.house} - {from_address.apartment}"
to_info = f"в {to_address.index} {from_address.city} {from_address.street} {from_address.house} - {from_address.apartment}"
cost_info = f"Стоимость {Mailing.cost} рублей"
print(track_info + from_info + to_info + cost_info)