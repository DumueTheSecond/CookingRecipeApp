from PyQt6.QtWidgets import QApplication, QMainWindow, QMessageBox
from PyQt6 import uic
import sys 
import json
class Menu(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("GUI/Main.ui", self)

        # Giữ các cửa sổ bằng thuộc tính để chúng không bị Python thu hồi.
        self.pasta_window = Pasta()
        self.chick_window = Chick()
        self.pizza_window = Pizza()
        self.straw_window = Straw()
        self.pancake_window = Pancakes()
        self.sandwich_window = Sandwich()
        


        self.But1.clicked.connect(self.pasta_window.show)
        self.But2.clicked.connect(self.chick_window.show)
        self.But3.clicked.connect(self.pizza_window.show)
        self.But4.clicked.connect(self.straw_window.show)
        self.Break.clicked.connect(self.sandwich_window.show)
        self.Break.clicked.connect(self.pancake_window.show)
        self.Pasta.clicked.connect(self.pasta_window.show)
        self.Fast.clicked.connect(self.pizza_window.show)
        self.Drinks.clicked.connect(self.straw_window.show)


        self.Categories.clicked.connect(self.go_to_page2)
        self.Home.clicked.connect(self.go_to_page1)

        self.stackedWidget.setCurrentIndex(0)

    def go_to_page1(self):
        self.stackedWidget.setCurrentIndex(0)

    def go_to_page2(self):
        self.stackedWidget.setCurrentIndex(1)

class Pasta(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("GUI/Pasta.ui", self)

class Pizza(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("GUI/Pizza.ui", self)

class Chick(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("GUI/Garlic chick.ui", self)

class Straw(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("GUI/Strawberry.ui", self)

class Pancakes(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("GUI/Pancakes.ui", self)

class Sandwich(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("GUI/Sandwich.ui", self)


class Register(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("GUI/Register.ui", self)

        self.DangKi.clicked.connect(self.check)
        self.Log.clicked.connect(self.chuyen_trang)

        self.msg_box = QMessageBox()

        self.Username = None
        self.Password = None

    def dangki(self):
        self.Username = self.TaiK_dk.text()
        self.Password = self.MatK_dk.text()

        with open("dangki.json", "w") as file:
            json.dump({
                "Username": self.Username,
                "Password": self.Password
            }, file)

    def load_data(self):
        with open("dangki.json", "r") as file:
            data = json.load(file)

        self.Username = data["Username"]
        self.Password = data["Password"]

    def check(self):
        if self.TaiK_dk.text() != None and self.MatK_dk.text() != None:
            self.dangki()
        else:
            self.msg_box.setText("Đăng kí thất bại (Thiếu thông tin yêu cầu)")
            self.msg_box.setIcon(QMessageBox.Icon.Warning)
            self.msg_box.show()


    def chuyen_trang(self):
        login.show()
        self.close()

User = Register()
User.load_data
Username = User.Username
Password = User.Password

class Login(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("GUI/Login.ui", self)

        self.Button.clicked.connect(self.dangnhap)
        self.Sign.clicked.connect(self.chuyen_trang_dk)
        self.menu = None
        self.msg_box = QMessageBox()
    def dangnhap(self):
        tk = self.TaiK.text()
        mk = self.MatK.text()
        if tk == Username and mk == Password :
            self.msg_box.setText("Đăng Nhập Thành công")
            self.msg_box.setIcon(QMessageBox.Icon.Information)
            self.msg_box.show()
            self.msg_box.exec()

            
            menu.show()
            self.close()
        else :
            self.msg_box.setText("Đăng nhập thất bại/Sai tài khoản hay mật khẩu")
            self.msg_box.setIcon(QMessageBox.Icon.Warning)
            self.msg_box.show()
            self.msg_box.exec()
    def chuyen_trang_dk(self):
        sign.show()
        self.close()



if __name__ == '__main__':
    app = QApplication(sys.argv)
    login = Login()
    sign = Register()
    menu = Menu()

    login.show()
    app.exec() 



 
