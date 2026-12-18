n = int(input("Enter number of cities: "))

cities = {}

for i in range(n):
    name = input("Enter city name: ")
    x = int(input("Enter x coordinate: "))
    y = int(input("Enter y coordinate: "))
    cities[name] = (x, y)


def distance(a, b):
    x1, y1 = cities[a]
    x2, y2 = cities[b]
    return ((x1 - x2) ** 2 + (y1 - y2) ** 2) ** 0.5


route = list(cities.keys())
route.append(route[0])

total = 0

for i in range(len(route) - 1):
    total += distance(route[i], route[i + 1])

print("Best Route:", route)
print("Total Distance:", round(total, 2))
