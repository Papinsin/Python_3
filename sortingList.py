Uz_car_list = ["Suzuki", "Chevrolet", "BMW", "li", "HuyndaI"]
# sorting Items in Alphabeticla order
# we can sort the items in reverse alphobetical order by choosing Uz_car_list.sort(reverse= True)
Uz_car_list.sort(reverse=False)
# .title is the atribute of a string not a list
print(Uz_car_list)
print(sorted(Uz_car_list))
print(len(Uz_car_list) + 1)
# home work part
soon_visit_places = ["NewYork", "Mekha",
                     "Samarkand", "Bukhara", "Sant-Pitersburg"]
print(soon_visit_places)
print(sorted(soon_visit_places))
print(sorted(soon_visit_places, reverse=True))
print(soon_visit_places)
soon_visit_places.sort(reverse=False)
print(soon_visit_places)
print(f"{len(soon_visit_places)} guests were invited")