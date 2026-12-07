target = 200000000
saved = 0
months_left = 48
days_left = months_left * 30

daily_needed = (target - saved)/days_left
weekly_needed = daily_needed*7
monthly_needed = (target-saved)/months_left

print(f"jeep Goal: {target:,} UGX")
print(f"Days left: {days_left}")
print(f"You need to save: {daily_needed:,.0f} UGX / day")
print(f"That's:{weekly_needed:,.0f} UGX / week")
print(f"that's:{monthly_needed:,.0f} UGX / month")

today_saved = int(input("How much did u really save today?"))
saved+=today_saved
print(f"New total saved: {saved:,}UGX")
print(f"Remaining: {target-saved:,} UGX")
with open("Jeep_log.txt", "a") as f:
	f.write(f"Saved {today_saved} - Total {saved}\n")
