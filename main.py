from datetime import datetime

print("=" * 40)
print("          RIVORA AI")
print("=" * 40)

name = input("What's your name? : ")

print(f"\nHello {name}!")
print("I'm Rivora.")
print("One day I'll become your personal AI assistant.")

now = datetime.now()

print("\nCurrent Date :", now.strftime("%d-%m-%Y"))
print("Current Time :", now.strftime("%I:%M:%S %p"))

print("\nMission Started 🚀")