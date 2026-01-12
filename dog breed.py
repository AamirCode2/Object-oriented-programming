class dog:

    def __init__(self, breed, color):
        self.breed = breed
        self.color = color

blu = dog("Norwegian Lundehund", "reddish-brown")
woo = dog("Azawakh", "dark fawn")

print("Blu's breed of dog is a {}.".format(blu.breed))
print("Woo's breed of dog is a {}.".format(woo.breed))

print("\nBlu is a {} color.". format(blu.color))
print("Woo is a {} color.". format(woo.color))