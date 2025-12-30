from datetime import datetime

print("=== Mood & Energy Tracker ===")
print("Type 'q' to quit.\n")

while True:
	mood = input("How do you feel right now? ")
	
	if mood.lower() == "q":
		print("Session ended.")
		break
		
	energy = input("Energy level (1 - 10): ")
	
	now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
	
	with open("mood_log.txt", "a") as file:
		file.write(f"{now} | Mood: {mood} | Energy: {energy}\n")
		
		print("Saved.\n")