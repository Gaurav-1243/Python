# Get inputs from the user
number = int(input("Enter the table number: "))
limit = int(input("Enter the limit (where to stop): "))

# The loop (adding 1 to the limit so it includes the last number)
for i in range(1, limit + 1):
    print(f"{number} * {i} = {number * i}")