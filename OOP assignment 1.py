class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage  # in GB
        self.battery = battery  # in mAh

    def call(self, number):
        print(f"{self.model} is calling {number}...")

    def charge(self):
        print(f"{self.model} is charging... Battery: {self.battery}mAh")

    def specs(self):
        return f"{self.brand} {self.model} with {self.storage}GB storage and {self.battery}mAh battery"

# Subclass with Inheritance and Overridden Method
class iPhone(Smartphone):
    def __init__(self, model, storage, battery, ios_version):
        super().__init__("Apple", model, storage, battery)
        self.ios_version = ios_version

    def charge(self):
        print(f"{self.model} with iOS {self.ios_version} is using fast charging...")

    def face_id(self):
        print(f"{self.model} is scanning face for Face ID...")

# Example usage
phone1 = Smartphone("Samsung", "Galaxy S23", 256, 4500)
print(phone1.specs())
phone1.call("+254712345678")
phone1.charge()

iphone = iPhone("iPhone 14 Pro", 512, 3200, "iOS 17")
print(iphone.specs())
iphone.charge()
iphone.face_id()
