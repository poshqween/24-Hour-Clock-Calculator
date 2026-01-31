# Ask User For Current Time
current_time = int(input("Enter the current time (0-23): "))
# Ask User For hours to wait
wait_hours = int(input("Enter the number of hours to wait: "))
alarm_time = (current_time + wait_hours) % 24
print (f"alarm will go off at: {alarm_time:}:00 hours.")
