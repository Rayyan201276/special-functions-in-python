def square(n):
    return n**2
print(square)#calling function by reference(address of the function where it is stored)
print(square(5))# calling function by value

#map functions
words = ["sword", "sheild", "potion"]

#map(function, iterable) returns a LAZY map object
loud = map(str.upper, words)
print(loud) #will print a amp object reference
print(list(loud))


#map with lambda function
prices = [19.99, 4.50, 120.00, 7.25]

doubled = list(map(lambda p: round(p *2, 2), prices))

print(doubled)

#map function with more than two iterables
base = [2, 3, 4]
exponent = [3, 2, 5]

#Extra iterables become extra arguments to the function
powers = list(map(pow, base,exponent))

print(powers)

#map function can be the alternate of list comprehensions
temps_c = [0, 20, 37, 100]

def to_fahrenheit(c):
    return c * 9 / 5 +32

#Same result, two idioms
via_map = list(map(to_fahrenheit, temps_c))
via_comp = [to_fahrenheit(c) for c in temps_c]

print(via_map)
print(via_comp)
print(via_map == via_comp)
