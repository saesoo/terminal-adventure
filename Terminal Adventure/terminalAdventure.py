## Terminal Adventure Game

ynhealth = 100
partnerhealth = 100

print("You and your partner decided it would be a good idea to go hiking without any map.")
print("You have been walking for hours and found yourself lost in the woods.")
print("Your partner suggests that turning around and going back is a good start.")
print("You think that going straight is the best option.")
print("What do you choose? (turn around/keep going)")

choice1 = input()
if choice1 == "turn around":
    print("You and your partner turned around and went back the way you came.")
    print("After walking for a while, you found a small cabin in the woods.")
    print("You decided to go inside and rest for a while.")
    print("While resting, you heard a noise outside the cabin.")
    print("You went outside to investigate and found a wild animal.")
    print("The animal attacked you and your partner, causing you to lose health.")
    ynhealth -= 20
    partnerhealth -= 30
    print(f"Your health: {ynhealth}")
    print(f"Partner's health: {partnerhealth}")
elif choice1 == "keep going":
    print("You and your partner decided to keep going straight.")
    print("After walking for a while, you found a river.")
    print("You decided to follow the river, hoping it would lead you to safety.")
    print("While following the river, you encountered a group of wild animals.")
    print("The animals attacked you and your partner, causing you to lose health.")
    ynhealth -= 30
    partnerhealth -= 20
    print(f"Your health: {ynhealth}")
    print(f"Partner's health: {partnerhealth}")
else:
    print("Invalid choice. Please choose 'turn around' or 'keep going'.")

print("===================================")

print("After the encounter, you and your partner decided to set up camp for the night.")
print("While setting up camp, you heard a noise in the distance.")
print("You decided to investigate the noise, while your partner stayed at the camp.")
print("You found a group of wild animals approaching the camp.")
print("You quickly ran back to the camp to warn your partner.")
print("The animals attacked the camp, causing you and your partner to lose more health.")
ynhealth -= 40
partnerhealth -= 40
print(f"Your health: {ynhealth}")
print(f"Partner's health: {partnerhealth}")

print("In order to survive the night, you decide to find a way to heal yourself.")
print("You can either go to a nearby river or a nearby clearing to find medicinal herbs.")
print("Where do you choose to go? (river/clearing)")

choice2 = input()
if choice2 == "river":
    print("You decided to go to the nearby river to find medicinal herbs.")
    print("No medicinal herbs were found, but you still stopped for a quick drink of the river's water.")
    ynhealth += 10
    print(f"Your health: {ynhealth}")
elif choice2 == "clearing":
    print("You decided to go to the nearby clearing to find medicinal herbs.")
    print("You found some medicinal herbs and brought them back to the camp for you and your partner.")
    ynhealth += 20
    partnerhealth += 20
    print(f"Your health: {ynhealth}")
    print(f"Partner's health: {partnerhealth}")
else:
    print("Invalid choice. Please choose 'river' or 'clearing'.")

print("===================================")

print("The next morning, y'all clean up camp and continue on your journey.")
print("After walking for a while, your partner hears a noise and decides to investigate.")
print("He thinks it could be a highway nearby.")
print("Do you go towards the noise or continue walking straight? (towards noise/keep going)")

choice3 = input()
if choice3 == "towards noise":
    print("You decided to go towards the noise.")
    print("You found a highway and a car stopped to give you a ride.")
    print("The driver was kind and took you to the nearest town.")
    print("You and your partner are safe now!")
elif choice3 == "keep going":
    print("You decided to keep going straight.")
    print("After walking for a while, you found a small village.")
    print("The villagers were kind and offered you food and shelter.")
    print("You and your partner are safe now!")
else:
    print("Invalid choice. Please choose 'towards noise' or 'keep going'.")
