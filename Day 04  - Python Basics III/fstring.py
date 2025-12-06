# f string method 

person = "Aditya"
Goldmedal = 3

print("\n" + person + " has " + str(Goldmedal) + " Gold medals.")


message = "\n %s has %s Gold medals" % (person, Goldmedal)
print(message)


# String.format() method

message = "\n {} has{} Gold medals".format(person, Goldmedal)
print(message)

message = "\n {1} has {0} Gold medals".format(Goldmedal, person)
print(message)

message = "\n {person} has {Goldmedal} Gold medals".format(person=person, Goldmedal=Goldmedal)
print(message)

player = {"person": person, "Goldmedal": Goldmedal}
message = "\n {person} has {Goldmedal} Gold medals".format(**player)
print(message)


# f-String method (Python 3.6+)
message = f"\n {person} has {Goldmedal} Gold medals"
print(message)

message = f"\n {person} has {2*5} Gold medals"
print(message)

message = f"\n {player['person']} has {2*5} Gold medals"
print(message)

num = 10
print(f"\n 2.25 times {num} is {2.25*num}")