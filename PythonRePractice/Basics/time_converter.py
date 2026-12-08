secs = int(input("Enter total number of secs: "))

# hours = int(secs/3600) (prefer floor division to return int)
hours = secs // 3600
minutes = (secs % 3600) // 60
remaining_sec = (secs % 3600) % 60

print("Hours:", hours)
print("Minutes: ", minutes)
print("Remaining seconds: ", remaining_sec)