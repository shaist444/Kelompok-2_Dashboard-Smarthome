from abc import ABC, abstractmethod


# ==================================================
# ABSTRACT CLASS
# ==================================================
class SmartDevice(ABC):

    def __init__(self, device_id, name, manufacturer):
        self.id = device_id
        self.name = name
        self.manufacturer = manufacturer
        self.__status = False

    def connect(self):
        self.__status = True

    def disconnect(self):
        self.__status = False

    def get_status(self):
        return self.__status

    def set_status(self, status):
        self.__status = status

    @abstractmethod
    def device_info(self):
        pass


# ==================================================
# SWITCHABLE DEVICE
# ==================================================
class SwitchableDevice(SmartDevice):

    def __init__(self, device_id, name, manufacturer):
        super().__init__(device_id, name, manufacturer)
        self.isOn = False

    def turnOn(self):
        self.isOn = True
        self.set_status(True)

    def turnOff(self):
        self.isOn = False
        self.set_status(False)

    def device_info(self):
        return f"Switchable Device : {self.name}"


# ==================================================
# LAMP
# ==================================================
class Lamp(SwitchableDevice):

    def turnOn(self):
        super().turnOn()
        print(f"Lamp {self.name} menyala")

    def dim(self, level):
        print(f"Brightness {level}%")

    def device_info(self):
        return f"Lamp : {self.name}"


# ==================================================
# AIR CONDITIONER
# ==================================================
class AC(SwitchableDevice):

    def __init__(self, device_id, name, manufacturer):
        super().__init__(device_id, name, manufacturer)
        self.temperature = 24
        self.fanSpeed = 1

    def turnOn(self):
        super().turnOn()
        print(f"AC {self.name} mulai mendinginkan ruangan")

    def setTemperature(self, temp):
        self.temperature = temp

    def setMode(self, mode):
        print(f"Mode AC : {mode}")

    def device_info(self):
        return f"Air Conditioner : {self.name}"


# ==================================================
# CCTV
# ==================================================
class CCTV(SwitchableDevice):

    def __init__(self, device_id, name, manufacturer):
        super().__init__(device_id, name, manufacturer)
        self.isRecording = False
        self.resolution = "1080p"

    def turnOn(self):
        super().turnOn()
        print(f"CCTV {self.name} aktif")

    def startRecording(self):
        self.isRecording = True

    def stopRecording(self):
        self.isRecording = False

    def streamLive(self):
        print("Streaming CCTV")

    def device_info(self):
        return f"CCTV : {self.name}"


# ==================================================
# SMART DOOR
# ==================================================
class SmartDoor(SwitchableDevice):

    def __init__(self, device_id, name, manufacturer):
        super().__init__(device_id, name, manufacturer)
        self.isLocked = True

    def turnOn(self):
        super().turnOn()
        print(f"Smart Door {self.name} siap digunakan")

    def lockDoor(self):
        self.isLocked = True

    def unlockDoor(self):
        self.isLocked = False

    def device_info(self):
        return f"Smart Door : {self.name}"


# ==================================================
# VACUUM CLEANER
# ==================================================
class VacuumCleaner(SwitchableDevice):

    def turnOn(self):
        super().turnOn()
        print(f"Vacuum Cleaner {self.name} mulai membersihkan")

    def startCleaning(self):
        print("Cleaning...")

    def device_info(self):
        return f"Vacuum Cleaner : {self.name}"


# ==================================================
# SENSOR
# ==================================================
class Sensor(SmartDevice):

    def __init__(self, device_id, name, manufacturer, unit):
        super().__init__(device_id, name, manufacturer)
        self.value = 0
        self.unit = unit

    def readData(self):
        return self.value

    def getReading(self):
        return f"{self.value} {self.unit}"

    def device_info(self):
        return f"Sensor : {self.name}"


# ==================================================
# SENSOR SUHU
# ==================================================
class SensorSuhu(Sensor):

    def __init__(self, device_id, name, manufacturer):
        super().__init__(
            device_id,
            name,
            manufacturer,
            "°C"
        )

    def getCurrentTemperature(self):
        return self.value

    def device_info(self):
        return f"Sensor Suhu : {self.name}"


# ==================================================
# SENSOR DAYA
# ==================================================
class SensorDaya(Sensor):

    def __init__(self, device_id, name, manufacturer):
        super().__init__(
            device_id,
            name,
            manufacturer,
            "Watt"
        )

    def getCurrentPowerUsage(self):
        return self.value

    def device_info(self):
        return f"Sensor Daya : {self.name}"


# ==================================================
# PANEL SURYA
# ==================================================
class PanelSurya(SmartDevice):

    def __init__(self, device_id, name, manufacturer):
        super().__init__(device_id, name, manufacturer)
        self.capacity = 1000
        self.currentCharge = 0

    def charge(self):
        self.currentCharge += 50

    def device_info(self):
        return f"Panel Surya : {self.name}"


# ==================================================
# INVERTER
# ==================================================
class Inverter(SmartDevice):

    def __init__(self, device_id, name, manufacturer):
        super().__init__(device_id, name, manufacturer)
        self.inputPower = 0
        self.outputPower = 0

    def convertDCtoAC(self):
        self.outputPower = self.inputPower * 0.9

    def getConversionRatio(self):
        if self.inputPower == 0:
            return 0

        return self.outputPower / self.inputPower

    def device_info(self):
        return f"Inverter : {self.name}"


# ==================================================
# BATERAI
# ==================================================
class Baterai(SmartDevice):

    def __init__(self, device_id, name, manufacturer):
        super().__init__(device_id, name, manufacturer)
        self.level = 100

    def charge(self):
        self.level = min(100, self.level + 10)

    def discharge(self):
        self.level = max(0, self.level - 10)

    def getBatteryLevel(self):
        return self.level

    def device_info(self):
        return f"Baterai : {self.name}"


# ==================================================
# DASHBOARD
# ==================================================
class SmartHomeDashboard:

    def __init__(self):
        self.devices = []

    def addDevice(self, device):
        self.devices.append(device)

    def removeDevice(self, device):
        self.devices.remove(device)

    def totalDevices(self):
        return len(self.devices)

    def onlineDevices(self):
        return sum(
            1
            for device in self.devices
            if device.get_status()
        )

    def refreshDashboard(self):

        print("\n===== SMART HOME DASHBOARD =====")

        for device in self.devices:
            print(device.device_info())