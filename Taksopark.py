class User:
    def __init__(self,name,phone,seria,age):
        self.name=name
        self.phone=phone
        self.seria=seria
        self.age=age
        self.is_active=True

class Car:
    def __init__(self,model,brand,year,seria):
        self.model=model
        self.brand=brand
        self.year=year
        self.seria=seria
        self.is_active=True

class Order:
    def __init__(self,user_id,car_id,date_start,date_end):
        self.user_id=user_id
        self.car_id=car_id
        self.date_start=date_start
        self.date_end=date_end

class Park:
    def __init__(self,title):
        self.title=title
        self.cars=[]
        self.orders=[]
        self.users=[]

    def add_car(self):
        model=input("model kiriting>>")
        brand=input("brand kiriting>>")
        year=input("yil kiriting>>")
        seria=input("seriya kiriting>>")
        yangi=Car(model,brand,year,seria)
        self.cars.append(yangi)

    def view_car(self):
        for i in self.cars:
            print(f"{i.model},{i.brand},{i.year},{i.seria}")

    def add_user(self):
        name=input("ism kiriting>>")
        phone=input("tel raqam:(+998 )")
        seria=input("seriya kiriting>>")
        age=input("yosh kiriting>>")
        yangi_user=User(name,phone,seria,age)
        self.users.append(yangi_user)

    def add_order(self):
        user_id=input("user seriyasi:>")
        car_id=input("car seriyasi:>")
        date_start=input("olingan sana:>")
        date_end=input("topshirilgan sana:>")
        yangi_order=Order(user_id,car_id,date_start,date_end)
        self.orders.append(yangi_order)

    def bosh_car(self):
        b_car=set()
        for x in self.orders:
            b_car.add(x.car_id)
        for car in self.cars:
            if car.seria not in b_car:
                print(f"bosh mashinalar: {car.seria}")

    def b_user(self):
        b_user=set()
        for y in self.orders:
            b_user.add(y.user_id)
        for user in self.users:
            if user.seria not in b_user:
                print(f"bo'sh user: {user.seria}")

    def user_c(self):
        for x in self.orders:
            user=None
            car=None
            for u in self.users:
                if u.seria==x.user_id:
                    user=u
                    break
            for c in self.cars:
                if c.seria==x.car_id:
                    car=c
                    break
            if user is not None and car is not None:
                print(f"{user.name} {user.seria}>>{car.seria} {car.model}")
        else:
            print("mashina olgan user yoq")


def meneger(p:Park):
    while True:
        print("1.mashinalarni qo'shish\n2.mashinalarni ko'rish\n3.user qo'shish\n4.order qo'shish\n5.bo'sh mashinalar\n6.bo'sh user\n7.band user va uning car\n8.break")
        kod=input("tanlovingiz>>")
        if kod=="1":
            p.add_car()
        elif kod=="2":
            p.view_car()
        elif kod=="3":
            p.add_user()
        elif kod=="4":
            p.add_order()
        elif kod=="5":
            p.bosh_car()
        elif kod=="6":
            p.b_user()
        elif kod=="7":
            p.user_c()
        else:
            break

x1=Park('title')
meneger(x1)
