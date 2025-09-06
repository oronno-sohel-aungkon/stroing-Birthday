
class Birthday:
    def __init__(self, day, month, year):
        self.day = day
        self.month = month
        self.year = year

    def __str__(self):
        # This method is called when you use `print()` on a Birthday object.
        # It formats the date nicely.
        return f"Month: {self.month}, Day: {self.day}, Year: {self.year}"



birthday_1 = Birthday(15, "March", 1990)
birthday_2 = Birthday(22, "July", 1985)
birthday_3 = Birthday(5, "January", 2001)
birthday_4 = Birthday(10, "September", 1999)
birthday_5 = Birthday(30, "December", 1978)

# Now let's print the stored birthdays to the console.
print("Here are the five birthdays:")
print(f"Birthday 1: {birthday_1}")
print(f"Birthday 2: {birthday_2}")
print(f"Birthday 3: {birthday_3}")
print(f"Birthday 4: {birthday_4}")
print(f"Birthday 5: {birthday_5}")
