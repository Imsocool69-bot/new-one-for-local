class Ride:
    def __init__(self, driver_name, distance_km):
        self.driver_name = driver_name
        self.distance_km = distance_km

    def calculate_fare(self):
        return 0

    def ride_type(self):
        return "Ride"

    def print_receipt(self):
        fare = self.calculate_fare()
        print(
            f"[{self.ride_type()}] Driver: {self.driver_name} | "
            f"{self.distance_km} km | Fare: {fare:,.0f} VND"
        )


class BikeRide(Ride):
    def calculate_fare(self):
        return 12_000 + 4_500 * self.distance_km

    def ride_type(self):
        return "Bike"


class CarRide(Ride):
    def __init__(self, driver_name, distance_km, seats):
        super().__init__(driver_name, distance_km)
        self.seats = seats

    def calculate_fare(self):
        if self.seats == 4:
            return 25_000 + 10_000 * self.distance_km
        if self.seats == 7:
            return 30_000 + 13_000 * self.distance_km
        raise ValueError("Seats must be 4 or 7")

    def ride_type(self):
        return f"Car {self.seats}-seat"


class PremiumCarRide(CarRide):
    def calculate_fare(self):
        return CarRide.calculate_fare(self) * 1.2

    def ride_type(self):
        return f"Premium {self.seats}-seat"


class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    def account_type(self):
        return "Account"

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit must be positive.")
        else:
            self._balance += amount

    def withdraw(self, amount):
        if amount > self._balance:
            print(f"Insufficient funds for {self.owner}")
            return False
        self._balance -= amount
        return True

    def month_end(self):
        pass

    def describe(self):
        return (
            f"{self.account_type()} | {self.owner} | "
            f"Balance: {self.balance:,} VND"
        )


class SavingsAccount(BankAccount):
    def __init__(self, owner, balance, interest_rate):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate
        self.withdrawals = 0

    def account_type(self):
        return "Savings"

    def withdraw(self, amount):
        if self.withdrawals >= 2:
            print(f"Withdrawal limit reached for {self.owner}")
            return False

        succeeded = super().withdraw(amount)
        if succeeded:
            self.withdrawals += 1
        return succeeded

    def month_end(self):
        interest = int(self.balance * self.interest_rate)
        self.deposit(interest)
        self.withdrawals = 0
        print(f"Interest paid to {self.owner}: {interest} VND")


class CheckingAccount(BankAccount):
    def __init__(self, owner, balance, overdraft_limit):
        super().__init__(owner, balance)
        self.overdraft_limit = overdraft_limit

    def account_type(self):
        return "Checking"

    def withdraw(self, amount):
        if amount > self.balance + self.overdraft_limit:
            print(f"Overdraft limit exceeded for {self.owner}")
            return False
        self._balance -= amount
        return True

    def month_end(self):
        if self.balance < 0:
            self._balance -= 50_000
            print(f"Overdraft fee charged to {self.owner}: 50,000 VND")