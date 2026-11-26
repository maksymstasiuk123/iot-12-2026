from enum import Enum

class Gender(Enum):
    FEMALE = "Female"
    MALE = "Male"
    NON_BINARY = "Non-binary"

class Guest:
    def __init__(self, guest_id, name, age, city, phone_number, gender):
        self.__id = guest_id
        self.set_name(name)
        self.set_age(age)
        self.set_city(city)
        self.set_phone_number(phone_number)
        self.set_gender(gender)

    def __del__(self):
        print(f"Guest {self.__name} deleted.")

    def get_id(self):
        return self.__id

    def get_name(self):
        return self.__name

    def get_age(self):
        return self.__age

    def get_city(self):
        return self.__city

    def get_phone_number(self):
        return self.__phone_number

    def get_gender(self):
        return self.__gender

    def set_name(self, name):
        if not isinstance(name, str) or name.strip() == "":
           raise ValueError("Name must not be empty")
        self.__name = name

    def set_age(self, age):
        if not isinstance(age, int) or age < 0:
            raise ValueError("Age must be a positive integer")
        self.__age = age

    def set_city(self, city):
        if not isinstance(city, str) or city.strip() == "":
            raise ValueError("City must not be empty")
        self.__city = city

    def set_phone_number(self, phone):
        if not isinstance(phone, str) or phone.strip() == "":
            raise ValueError("Phone number must not be empty")
        self.__phone_number = phone

    def set_gender(self, gender):
        if not isinstance(gender, Gender):
            raise ValueError("Invalid gender")
        self.__gender = gender

    def isLuckyPhoneNumber(self):
        return self.__phone_number.count("7") > 3

    def display(self):
        print(f"ID: {self.__id}")
        print(f"Name: {self.__name}")
        print(f"Age: {self.__age}")
        print(f"City: {self.__city}")
        print(f"Phone: {self.__phone_number}")
        print(f"Gender: {self.__gender.value}")
        print(f"Lucky phone: {self.isLuckyPhoneNumber()}")
        print("-" * 35)
        
        
class Party:
    def __init__(self, day, reason):
        self.__day = day
        self.__reason = reason
        self.__guests = []

    def __del__(self):
        print("Party deleted.")
        
    def get_guests(self):
        return self.__guests.copy()
    
    def add_guest(self, guest):
    
     def add_guest(self, guest):
         if not isinstance(guest, Guest):
            raise TypeError("guest must be an instance of Guest")
         self.__guests.append(guest)

    def findAverageAge(self, gender):
        if not isinstance(gender, Gender):
            raise TypeError("gender must be an instance of Gender ")
        
        selected = [g.get_age() for g in self.__guests if g.get_gender() == gender]
        
        if len(selected) == 0:
            raise ValueError("No guests with this gender")
        
        return sum(selected) / len(selected)

    def sortById(self):
        self.__guests.sort(key=lambda guest: guest.get_id())

    def displayGuests(self):
        print(f"\nParty: {self.__reason}")
        print(f"Day: {self.__day}\n")

        for guest in self.__guests:
            guest.display()
            

def main():
    party = Party("20.11.2026", "Birthday")
    
    g1 = Guest(1, "Ivan", 20, "Lviv", "0987873695", Gender.MALE)
    g2 = Guest(2, "Anna", 20, "Lviv", "0983473645", Gender.FEMALE)
    g3 = Guest(5, "Ivan", 20, "Lviv", "0988773643", Gender.MALE)
    
    party.add_guest(g1)
    party.add_guest(g2)    
    party.add_guest(g3)
    
    for guest in party.get_guests():
        print(guest.get_name())
        
        
    print("Guests before sorting:")
    party.displayGuests()

    party.sortById()

    print("\nGuests after sorting by ID:")
    party.displayGuests()

    print("Average age (MALE):", party.findAverageAge(Gender.MALE))
    print("Average age (FEMALE):", party.findAverageAge(Gender.FEMALE))
    print("Average age (NON_BINARY):", party.findAverageAge(Gender.NON_BINARY))

if __name__ == "__main__":
   main() 
    