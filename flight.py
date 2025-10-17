# Flight class
class Flight:
    def __init__(self, flight_number, destination, capacity):
        self.flight_number = flight_number
        self.destination = destination
        self.capacity = capacity
        self.booked_seats = 0

    def book_seat(self):
        if self.booked_seats < self.capacity:
            self.booked_seats += 1
            return True
        return False

    def cancel_seat(self):
        if self.booked_seats > 0:
            self.booked_seats -= 1 
            return True
        return False

    def available_seats(self):
        return self.capacity - self.booked_seats


# Passenger class
class Passenger:
    def __init__(self, name, passport_number):
        self.name = name
        self.passport_number = passport_number

    def book_flight(self, flight: Flight):
        if flight.book_seat():
            print(f"{self.name} booked a seat on Flight {flight.flight_number} ({flight.destination}).")
        else:
            print("No seats available on this flight.")

    def cancel_flight(self, flight: Flight):
        if flight.cancel_seat():
            print(f"{self.name} canceled a seat on Flight {flight.flight_number}.")
        else:
            print("No booking to cancel on this flight.")


# Airline class
class Airline:
    def __init__(self, name):
        self.name = name
        self.flights = []

    def add_flight(self, flight: Flight):
        self.flights.append(flight)

    def show_flights(self):
        print(f"\nFlights for {self.name}:")
        for i, flight in enumerate(self.flights, start=1):
            print(f"{i}. Flight {flight.flight_number} | Destination: {flight.destination} | "
                  f"Seats Available: {flight.available_seats()}")


# ----------- INTERACTIVE DEMO ------------
if __name__ == "__main__":
    airline = Airline("Group 2 Airlines")

    # Add some flights
    flight1 = Flight("SH101", "Accra", 3)
    flight2 = Flight("SH202", "Tamale", 2)
    flight3 = Flight("SH303", "Sunyani", 5)
    airline.add_flight(flight1)
    airline.add_flight(flight2)
    airline.add_flight(flight3)

    print("Welcome to Group 2 Airlines Reservation System ✈️")

    name = input("Enter your name: ")
    passport = input("Enter your passport number: ")
    passenger = Passenger(name, passport)

    while True:
        print("\n--- MENU ---")
        print("1. Show Flights")
        print("2. Book Flight")
        print("3. Cancel Seat")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            airline.show_flights()

        elif choice == "2":
            airline.show_flights()
            try:
                flight_choice = int(input("Select flight number to book: ")) - 1
                if 0 <= flight_choice < len(airline.flights):
                    passenger.book_flight(airline.flights[flight_choice])
                else:
                    print("Invalid flight selection.")
            except ValueError:
                print("Please enter a valid number.")

        elif choice == "3":
            airline.show_flights()
            try:
                flight_choice = int(input("Select flight number to cancel: ")) - 1
                if 0 <= flight_choice < len(airline.flights):
                    passenger.cancel_flight(airline.flights[flight_choice])
                else:
                    print("Invalid flight selection.")
            except ValueError:
                print("Please enter a valid number.")

        elif choice == "4":
            print("Thank you for using Group 2 Airlines. Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")