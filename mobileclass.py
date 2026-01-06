class Mobile:
    def __init__(self, battery):
        self.battery = battery

    def texting(self):
        print("message sent successfully...")

    def charge(self):
        print(f"battery is now at {self.battery}%")

mobile1 = Mobile(75)
mobile1.texting()
mobile1.charge()
