from dashboard.devices import Lamp, AC, CCTV

lamp = Lamp(
    1,
    "Living Room",
    "Philips"
)

ac = AC(
    2,
    "Bedroom",
    "LG"
)

cctv = CCTV(
    3,
    "Outdoor",
    "Hikvision"
)

devices = [lamp, ac, cctv]

print("=== TEST POLYMORPHISM ===")

for device in devices:
    device.turnOn()

print("\n=== DEVICE INFO ===")

for device in devices:
    print(device.device_info())