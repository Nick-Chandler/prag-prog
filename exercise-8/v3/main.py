import re

def minutes_past_midnight(time:str) -> int:

	if time_12 := re.fullmatch(r'([1-9]|0[1-9]|1[0-2])(:[0-5][0-9])?(am|pm)',time):
		hours,minutes,period = int(time_12.groups()[0]), time_12.groups()[1], time_12.groups()[2]
		hours = int(hours) % 12
		hours += 12 if period == "pm" else 0
		minutes = int(minutes[1:]) if minutes else 0
		return hours * 60 + minutes
		
	if time_24 := re.fullmatch(r'(0|0?[0-9]|1[0-9]|2[0-3]):([0-5][0-9])',time):
		hours, minutes = int(time_24.groups()[0]), int(time_24.groups()[1])
		return hours * 60 + minutes
	raise ValueError(f"Invalid Time entered - {time}")

if __name__ == "__main__":
	times = ("4pm","7:38pm","23:42","3:16","3:16am","5:00","5:00pm")
	for t in times:
		print(f"{t} --> {minutes_past_midnight(t)}")
