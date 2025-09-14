# Program 1: Month to Season (using tuple)

seasons = ("Winter", "Spring", "Summer", "Autumn")

month = int(input("Enter the number of a month (1-12): "))

if month in (12, 1, 2):
    season = seasons[0]  # Winter
elif month in (3, 4, 5):
    season = seasons[1]  # Spring
elif month in (6, 7, 8):
    season = seasons[2]  # Summer
elif month in (9, 10, 11):
    season = seasons[3]  # Autumn
else:
    season = "Invalid month"

print("Season:", season)



# Program 2: Unique Names (using set)

names = set()

while True:
    name = input("Enter a name (leave empty to stop): ")
    if name == "":
        break
    if name in names:
        print("Existing name")
    else:
        print("New name")
        names.add(name)

print("\nFinal list of names:")
for n in names:
    print(n)




# Bonus: Using dictionary to count name occurrences

name_counts = {}

while True:
    name = input("Enter a name (leave empty to stop): ")
    if name == "":
        break
    if name in name_counts:
        name_counts[name] += 1
        print("Existing name")
    else:
        name_counts[name] = 1
        print("New name")

print("\nFinal names and counts:")
for n, count in name_counts.items():
    print(f"{n}: {count} time(s)")
