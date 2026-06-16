'''Q6. List & Tuple Operations:
• Create a list of 8 city names
• Print first 4 cities 
• Print last 4 cities 
• Add a new city at end 
• Remove the first city 
• Convert list to tuple and print'''

cities = ["Bhopal", "Delhi", "Mumbai", "Kolkata", "Jaipur", "Patna", "Lucknow", "Chennai"]

print("First 4 cities:", cities[:4])

print("Last 4 cities:", cities[-4:])

cities.append("Bangalore") 

cities.pop(0)

cities_tuple = tuple(cities)
print("Cities as tuple:", cities_tuple)
