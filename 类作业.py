class Device:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    def introduce(self):
        print(f"品牌：{self.brand}，型号：{self.model}，价格：{self.price}元")

    def power_on(self):
        print(f"{self.brand} {self.model} 正在开机...")

    def power_off(self):
        print(f"{self.brand} {self.model} 已关机")

class Phone(Device):

    def __init__(self, brand, model, price, camera_pixels):
        super().__init__(brand, model, price)
        self.camera_pixels = camera_pixels

    def power_on(self):
        print(f"{self.brand} {self.model}：开机动画中... 欢迎使用！")

    def take_photo(self):
        print(f"{self.brand} {self.model} 正在拍照，像素：{self.camera_pixels}万")

class Laptop(Device):

    def power_on(self):
        print(f"{self.brand} {self.model}：Windows 正在启动...")

    def run_program(self, program_name):
        print(f"{self.brand} {self.model} 正在运行 {program_name}")

if __name__ == "__main__":
    phone = Phone("华为", "Mate 60", 6999, 5000)
    phone.introduce()
    phone.power_on()
    phone.take_photo()
    phone.power_off()

    laptop = Laptop("联想", "ThinkPad X1", 9999)
    laptop.introduce()
    laptop.power_on()
    laptop.run_program("PyCharm")
    laptop.power_off()