print("SUPERHEROES: CHAOS AT SEA!")
print("Loki secretly controls one hero to destroy a passenger ship.")

print("\n1. Hulk")
print("2. Wolverine")
print("3. Spider-Man")

hero = input("Which hero does Loki control? Enter 1, 2 or 3: ")

if hero == "1":
    print("\nHulk starts smashing the ship!")
    print("Spider-Man webs his hands while Wolverine rescues passengers.")

elif hero == "2":
    print("\nWolverine starts cutting through the ship!")
    print("Spider-Man traps his claws while Hulk blocks the engine room.")

elif hero == "3":
    print("\nSpider-Man pulls the ship apart with his webs!")
    print("Wolverine cuts the webs while Hulk catches Spider-Man.")

else:
    print("Invalid choice.")
    raise SystemExit

print("\nThe two heroes break Loki's spell and free their friend!")
print("Suddenly, Doctor Doom lands on the ship!")
print("Doom says, 'Thank you, Loki. I will take over from here!'")

print("\n1. Chase Loki")
print("2. Attack Doom individually")
print("3. Work together and protect the ship")

action = input("What should the heroes do? Enter 1, 2 or 3: ")

if action == "1":
    print("\nThe heroes chase Loki and capture him.")
    print("But Doom steals the ship's secret power source and escapes!")
    print("ENDING 1: The passengers are safe, but Doom will return.")

elif action == "2":
    print("\nEach hero attacks Doom alone.")
    print("Doom's energy shield throws them into the sea!")
    print("They rescue the passengers, but Doom destroys the empty ship.")
    print("ENDING 2: Doom wins this round!")
    print("Hulk says, 'Hulk wants ticket refund!'")

elif action == "3":
    print("\nSpider-Man webs Doom's hands.")
    print("Wolverine damages Doom's shield generator.")
    print("Hulk locks Doom inside a reinforced cargo container!")
    print("ENDING 3: The heroes save the ship and defeat Doom!")
    print("Spider-Man says, 'Your delivery has been successfully packed!'")

else:
    print("Invalid choice. Please run the program again.")