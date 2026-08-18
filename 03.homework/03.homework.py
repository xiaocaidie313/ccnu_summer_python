class vehicle:
    def_init_(self,brand,max_speed):
        self.brand =brand
        self.max_speed =max_speed
    def_show_information(self):
    print(f"品牌:{self.brand},最高时速：{self.max_speed}km/h")
    def move(self):
        print(f"交通工具正在行驶")
class car(vehivle):
    def_init_(self,brand,max_speed,seat_number):
        super()._init_(brand,max_speed)
        self.seat_number =seat_number
    def move(self):
        print(f"{self.brand}汽车在公路上飞驰")
    def open_air_condition(self）：
    print(f"打开{self.brand}汽车的空调")
class plane(vehicle):
    def_init_(self,brand,max_speed,flight_range):
        super()._init_(brand,max_speed)
        self.flight_range =flight_range
    def move(self):
        print(f"{self.brand}飞机在高空翱翔")
    def take_off(self):
        print(f"{self.brand}飞机准备起飞，航程{self.flight_range}公里")
        if_name_=="_main_":
            car=car("宝马",200,5)
            plane=plane("波音",900,6000)
            car.show_information()
            car.move()
            car.open_air_condition()
            print("-"*40)
            plane.show_information()
            plane.move()
            plane.take_off()