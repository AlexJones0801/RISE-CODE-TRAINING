# R. Age in Days

n = int(input())

month_days = 30

years = n // 365
remaining_days = n % 365
months = remaining_days // 30
days = remaining_days % 30

print(f"{years} years")
print(f"{months} months")
print(f"{days} days")
