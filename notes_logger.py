from datetime import datetime

print("=== Daily Notes Logger")
print("Type 'q' to quit.\n")

while True:
	note = input("Write a note: ")
	
	if note.lower() == "q":
		print("Notes saved. Goodbye.")
		break
		
	now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
	
	with open("daily_notes.txt", "a") as file:
		file.write(f"{now} - {note}\n")