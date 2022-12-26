from PyQt6 import QtCore, QtWidgets, QtGui
from PyQt6.QtCore import QSize, QRegularExpression, Qt
from PyQt6.QtGui import QFont, QRegularExpressionValidator
from PyQt6.QtWidgets import QMessageBox, QErrorMessage, QSizePolicy, QWhatsThis, QWidget

from FirmaProjekt.UiMain.anotherFunction import returnToMain, connectToDataBase


class addEmployee(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1086, 578)
        MainWindow.setStyleSheet("background:rgba(0,0,0,0.8);\n"
                                 "border-radius:15px;\n"
                                 "QLineEdit\n"
                                 "{\n"
                                 "    background:transparent;\n"
                                 "    border:none;\n"
                                 "color:white;\n"
                                 "    border-bottom:1px solid #717072;\n"
                                 "font-size:24px;\n"
                                 "}")
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.horizontalLayout = QtWidgets.QHBoxLayout(self.centralwidget)
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.verticalLayout_2 = QtWidgets.QVBoxLayout()
        self.verticalLayout_2.setContentsMargins(-1, 0, 0, 0)
        self.verticalLayout_2.setSpacing(6)
        self.verticalLayout_2.setObjectName("verticalLayout_2")
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setStyleSheet("font: 800 22pt \"Cantarell\";\n"
                                 "color:#ffffff;\n"
                                 "background:transparent;")
        self.label.setObjectName("label")
        self.verticalLayout_2.addWidget(self.label, 0, QtCore.Qt.AlignmentFlag.AlignHCenter)
        self.gridLayout_2 = QtWidgets.QGridLayout()
        self.gridLayout_2.setObjectName("gridLayout_2")
        self.adress = QtWidgets.QLineEdit(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.adress.sizePolicy().hasHeightForWidth())
        self.adress.setSizePolicy(sizePolicy)
        self.adress.setMinimumSize(QtCore.QSize(350, 30))
        self.adress.setMaximumSize(QtCore.QSize(16777215, 65))
        self.adress.setStyleSheet("QLineEdit\n"
                                  "{\n"
                                  "    background:transparent;\n"
                                  "    border:none;\n"
                                  "color:white;\n"
                                  "    border-bottom:1px solid #717072;\n"
                                  "font-size:24px;\n"
                                  "}")
        self.adress.setText("")
        self.adress.setObjectName("adress")
        self.gridLayout_2.addWidget(self.adress, 2, 1, 1, 1)
        self.horizontalLayout_4 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_4.setObjectName("horizontalLayout_4")
        self.addData_2 = QtWidgets.QPushButton(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.addData_2.sizePolicy().hasHeightForWidth())
        self.addData_2.setSizePolicy(sizePolicy)
        self.addData_2.setMinimumSize(QtCore.QSize(150, 50))
        self.addData_2.setMaximumSize(QtCore.QSize(250, 55))
        self.addData_2.setStyleSheet("QPushButton\n"
                                     "{\n"
                                     "    background:#5e61ff;\n"
                                     "    border-radius: 50px;\n"
                                     "}\n"
                                     "QPushButton\n"
                                     "{\n"
                                     "color:white;\n"
                                     "border-radius:15px;\n"
                                     "font: 800 14pt\n"
                                     "}\n"
                                     "QPushButton:hover\n"
                                     "{\n"
                                     "color:#333;\n"
                                     "border-radius:15px;\n"
                                     "background: #49ebff;\n"
                                     "}\n"
                                     "")
        self.addData_2.setObjectName("addData_2")
        self.horizontalLayout_4.addWidget(self.addData_2)
        self.gridLayout_2.addLayout(self.horizontalLayout_4, 7, 1, 1, 1)
        self.minit = QtWidgets.QLineEdit(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.minit.sizePolicy().hasHeightForWidth())
        self.minit.setSizePolicy(sizePolicy)
        self.minit.setMinimumSize(QtCore.QSize(350, 30))
        self.minit.setMaximumSize(QtCore.QSize(16777215, 65))
        self.minit.setStyleSheet("QLineEdit\n"
                                 "{\n"
                                 "    background:transparent;\n"
                                 "    border:none;\n"
                                 "color:white;\n"
                                 "    border-bottom:1px solid #717072;\n"
                                 "font-size:24px;\n"
                                 "}")
        self.minit.setObjectName("minit")
        self.gridLayout_2.addWidget(self.minit, 4, 0, 1, 1)
        self.ssn = QtWidgets.QLineEdit(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.ssn.sizePolicy().hasHeightForWidth())
        self.ssn.setSizePolicy(sizePolicy)
        self.ssn.setMinimumSize(QtCore.QSize(350, 30))
        self.ssn.setMaximumSize(QtCore.QSize(16777215, 65))
        self.ssn.setStyleSheet("QLineEdit\n"
                               "{\n"
                               "    background:transparent;\n"
                               "    border:none;\n"
                               "color:white;\n"
                               "    border-bottom:1px solid #717072;\n"
                               "font-size:24px;\n"
                               "}")
        # self.ssn.setEchoMode(QtWidgets.QLineEdit.EchoMode.Password)
        self.ssn.setObjectName("ssn")
        self.gridLayout_2.addWidget(self.ssn, 6, 0, 1, 1)
        self.sex = QtWidgets.QLineEdit(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.sex.sizePolicy().hasHeightForWidth())
        self.sex.setSizePolicy(sizePolicy)
        self.sex.setMinimumSize(QtCore.QSize(350, 30))
        self.sex.setMaximumSize(QtCore.QSize(16777215, 65))
        self.sex.setStyleSheet("QLineEdit\n"
                               "{\n"
                               "    background:transparent;\n"
                               "    border:none;\n"
                               "color:white;\n"
                               "    border-bottom:1px solid #717072;\n"
                               "font-size:24px;\n"
                               "}")
        self.sex.setObjectName("sex")
        self.gridLayout_2.addWidget(self.sex, 5, 1, 1, 1)
        self.salary = QtWidgets.QLineEdit(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.salary.sizePolicy().hasHeightForWidth())
        self.salary.setSizePolicy(sizePolicy)
        self.salary.setMinimumSize(QtCore.QSize(350, 30))
        self.salary.setMaximumSize(QtCore.QSize(16777215, 65))
        self.salary.setStyleSheet("QLineEdit\n"
                                  "{\n"
                                  "    background:transparent;\n"
                                  "    border:none;\n"
                                  "color:white;\n"
                                  "    border-bottom:1px solid #717072;\n"
                                  "font-size:24px;\n"
                                  "}")
        self.salary.setObjectName("salary")
        self.gridLayout_2.addWidget(self.salary, 4, 1, 1, 1)
        self.superSsn = QtWidgets.QLineEdit(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.superSsn.sizePolicy().hasHeightForWidth())
        self.superSsn.setSizePolicy(sizePolicy)
        self.superSsn.setMinimumSize(QtCore.QSize(350, 30))
        self.superSsn.setMaximumSize(QtCore.QSize(16777215, 65))
        self.superSsn.setStyleSheet("QLineEdit\n"
                                    "{\n"
                                    "    background:transparent;\n"
                                    "    border:none;\n"
                                    "color:white;\n"
                                    "    border-bottom:1px solid #717072;\n"
                                    "font-size:24px;\n"
                                    "}")
        self.superSsn.setObjectName("superSsn")
        self.gridLayout_2.addWidget(self.superSsn, 6, 1, 1, 1)
        self.firstName = QtWidgets.QLineEdit(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.firstName.sizePolicy().hasHeightForWidth())
        self.firstName.setSizePolicy(sizePolicy)
        self.firstName.setMinimumSize(QtCore.QSize(350, 30))
        self.firstName.setMaximumSize(QtCore.QSize(16777215, 65))
        self.firstName.setStyleSheet("QLineEdit\n"
                                     "{\n"
                                     "    background:transparent;\n"
                                     "    border:none;\n"
                                     "color:white;\n"
                                     "    border-bottom:1px solid #717072;\n"
                                     "font-size:24px;\n"
                                     "}")
        self.firstName.setText("")
        self.firstName.setObjectName("firstName")
        self.gridLayout_2.addWidget(self.firstName, 1, 0, 1, 1)
        self.dno = QtWidgets.QLineEdit(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.dno.sizePolicy().hasHeightForWidth())
        self.dno.setSizePolicy(sizePolicy)
        self.dno.setMinimumSize(QtCore.QSize(350, 30))
        self.dno.setMaximumSize(QtCore.QSize(16777215, 65))
        self.dno.setStyleSheet("QLineEdit\n"
                               "{\n"
                               "    background:transparent;\n"
                               "    border:none;\n"
                               "color:white;\n"
                               "    border-bottom:1px solid #717072;\n"
                               "font-size:24px;\n"
                               "}")
        self.dno.setText("")
        self.dno.setObjectName("dno")
        self.gridLayout_2.addWidget(self.dno, 5, 0, 1, 1)
        self.horizontalLayout_5 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_5.setObjectName("horizontalLayout_5")
        self.cancelButton_2 = QtWidgets.QPushButton(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.cancelButton_2.sizePolicy().hasHeightForWidth())
        self.cancelButton_2.setSizePolicy(sizePolicy)
        self.cancelButton_2.setMinimumSize(QtCore.QSize(150, 50))
        self.cancelButton_2.setMaximumSize(QtCore.QSize(250, 55))
        self.cancelButton_2.setStyleSheet("QPushButton\n"
                                          "{\n"
                                          "    background:red;\n"
                                          "    border-radius: 60px;\n"
                                          "}\n"
                                          "QPushButton\n"
                                          "{\n"
                                          "color:white;\n"
                                          "border-radius:15px;\n"
                                          "font: 800 14pt\n"
                                          "}\n"
                                          "QPushButton:hover\n"
                                          "{\n"
                                          "color:#333;\n"
                                          "border-radius:15px;\n"
                                          "background: #49ebff;\n"
                                          "}\n"
                                          "")
        self.cancelButton_2.setObjectName("cancelButton_2")
        self.horizontalLayout_5.addWidget(self.cancelButton_2)
        self.gridLayout_2.addLayout(self.horizontalLayout_5, 7, 0, 1, 1)
        self.lastName = QtWidgets.QLineEdit(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.lastName.sizePolicy().hasHeightForWidth())
        self.lastName.setSizePolicy(sizePolicy)
        self.lastName.setMinimumSize(QtCore.QSize(350, 30))
        self.lastName.setMaximumSize(QtCore.QSize(16777215, 65))
        self.lastName.setStyleSheet("QLineEdit\n"
                                    "{\n"
                                    "    background:transparent;\n"
                                    "    border:none;\n"
                                    "color:white;\n"
                                    "    border-bottom:1px solid #717072;\n"
                                    "font-size:24px;\n"
                                    "}")
        self.lastName.setObjectName("lastName")
        self.gridLayout_2.addWidget(self.lastName, 1, 1, 1, 1)
        self.birthday = QtWidgets.QLineEdit(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.birthday.sizePolicy().hasHeightForWidth())
        self.birthday.setSizePolicy(sizePolicy)
        self.birthday.setMinimumSize(QtCore.QSize(350, 30))
        self.birthday.setMaximumSize(QtCore.QSize(16777215, 65))
        self.birthday.setStyleSheet("QLineEdit\n"
                                    "{\n"
                                    "    background:transparent;\n"
                                    "    border:none;\n"
                                    "color:white;\n"
                                    "    border-bottom:1px solid #717072;\n"
                                    "font-size:24px;\n"
                                    "}")
        self.birthday.setText("")
        self.birthday.setObjectName("birthday")
        self.gridLayout_2.addWidget(self.birthday, 2, 0, 1, 1)
        self.verticalLayout_2.addLayout(self.gridLayout_2)
        self.horizontalLayout.addLayout(self.verticalLayout_2)
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 1086, 21))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)
        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "MainWindow"))
        self.label.setText(_translate("MainWindow", "Please fill in all fields to add a new employee"))
        self.adress.setPlaceholderText(_translate("MainWindow", "Adress"))
        self.addData_2.setText(_translate("MainWindow", "Add data"))
        self.minit.setPlaceholderText(_translate("MainWindow", "Minit"))
        self.ssn.setPlaceholderText(_translate("MainWindow", "SSN"))
        self.sex.setPlaceholderText(_translate("MainWindow", "Sex"))
        self.salary.setPlaceholderText(_translate("MainWindow", "Salary"))
        self.superSsn.setPlaceholderText(_translate("MainWindow", "Super SSN"))
        self.firstName.setPlaceholderText(_translate("MainWindow", "First name"))
        self.dno.setPlaceholderText(_translate("MainWindow", "DNO"))
        self.cancelButton_2.setText(_translate("MainWindow", "cancel"))
        self.lastName.setPlaceholderText(_translate("MainWindow", "Last name"))
        self.birthday.setPlaceholderText(_translate("MainWindow", "Birthdate"))

        self.isClicked()
        self.gridLayout_2.setAlignment(QtCore.Qt.AlignmentFlag.AlignVCenter)
        self.gridLayout_2.setSpacing(40)
        self.setLineeditBirthdateFormat()
        self.setNameFormat(self.firstName)
        self.setNameFormat(self.lastName)
        self.setSSNFormat(self.ssn)
        self.setSSNFormat(self.superSsn)
        self.adress.setMaxLength(30)
        self.setSexFormat()
        self.setMinitFormat()
        self.setSalaryFormat()
        self.setDNOFormat()

    # define a constructor
    def __init__(self, HauptMainWindow, Ui_MainWindow):
        self.HauptMainWindow = HauptMainWindow
        self.Ui_MainWindow = Ui_MainWindow

    '''
    def retranslateUi(self, MainWindow):
        # to ovverride a funktion with out to write a funktion complete again
        super().retranslateUi(MainWindow)

    '''

    def isClicked(self):
        self.cancelButton_2.clicked.connect(lambda: returnToMain(self, self.Ui_MainWindow, self.HauptMainWindow))
        self.addData_2.clicked.connect(self.addEmployee)

    def addEmployee(self):
        firstName = self.firstName.text()
        lastName = self.lastName.text()
        birthDay = self.birthday.text()
        adress = self.adress.text()
        minit = self.minit.text()
        salary = self.salary.text()
        dno = self.dno.text()
        sex = self.sex.text()
        ssn = self.ssn.text()
        superssn = self.superSsn.text()
        db = connectToDataBase()
        cursor = db.cursor()
        print("Connected1")  # to do later for break the funktion if error habens with the connection
        sql = "INSERT INTO EMPLOYEE VALUES(%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"
        values = (firstName, minit, lastName, ssn, birthDay, adress, sex, salary, superssn, dno)
        try:
            cursor.execute(sql, values)  # to do the sql command
            db.commit()
        except:
            # print("error catched!", db.error())
            self.msg = QMessageBox()
            self.msg.setIcon(QMessageBox.Icon.Critical)
            self.msg.setWindowTitle("DataBase Error")
            self.msg.setText(db.error())
            self.msg.setStyleSheet(
                "color:white;\n"
                "border-bottom:1px solid #717072;\n"
                "font-size:20px;\n"
                "button { width:580px; display: inline-block; }"
                # "width:250%;\n"
                # "min-height:350px;\n"
                # "height: 100%;\n"
            )
            self.msg.show()
            db.close()
            return

        # print("error catched!", db.error())
        self.msg = QMessageBox()
        self.msg.setIcon(QMessageBox.Icon.Information)
        self.msg.setWindowTitle("Data Save")
        self.msg.setText("Date saved successfully")
        self.msg.setStyleSheet(
            "color:white;\n"
            "border-bottom:1px solid #717072;\n"
            "font-size:20px;\n"
            "button { width:580px; display: inline-block; }"
            # "width:250%;\n"
            # "min-height:350px;\n"
            # "height: 100%;\n"
        )
        self.msg.show()
        db.close()

    def setLineeditBirthdateFormat(self):
        # https://stackoverflow.com/questions/53611816/input-mask-and-validator-for-date-in-qlineedit
        # rDate = QRegularExpression("(0[1-9]|[12][0-9]|3[01])-(0[1-9]|[1][0-2])-(19[0-9][0-9]|20[0-9][0-9])")
        rDate = QRegularExpression("(19[0-9][0-9]|20[0-9][0-9])-([1-9]|[1][0-2])-(0[1-9]|[12][0-9]|3[01])")
        valida = QRegularExpressionValidator(rDate)
        self.birthday.setValidator(valida)

    def setNameFormat(self, widget):
        # https://stackoverflow.com/questions/53611816/input-mask-and-validator-for-date-in-qlineedit
        # rDate = QRegularExpression("([A-Z]|[a-z]|[ä]|[Ä]|[ü]|[Ü]|[ö]|[Ö])+")
        rDate = QRegularExpression("[A-Za-zäüöÄÜÖ]*")
        valida = QRegularExpressionValidator(rDate)
        widget.setValidator(valida)
        widget.setMaxLength(10)

    def setSSNFormat(self, widget):
        rDate = QRegularExpression("[1-9][0-9]*")
        valida = QRegularExpressionValidator(rDate)
        widget.setValidator(valida)
        widget.setMaxLength(9)
    def setSexFormat(self):
        rDate = QRegularExpression("[MF]")
        valida = QRegularExpressionValidator(rDate)
        self.sex.setValidator(valida)
        self.sex.setMaxLength(1)
    def setMinitFormat(self):
        rDate = QRegularExpression("[A-Z]")
        valida = QRegularExpressionValidator(rDate)
        self.minit.setValidator(valida)
        self.minit.setMaxLength(1)

    def setSalaryFormat(self):
        rDate = QRegularExpression("[1-9][0-9]*")
        valida = QRegularExpressionValidator(rDate)
        self.salary.setValidator(valida)
        self.salary.setMaxLength(5)
    def setDNOFormat(self):
        rDate = QRegularExpression("[1-9]")
        valida = QRegularExpressionValidator(rDate)
        self.dno.setValidator(valida)
        self.dno.setMaxLength(1)


'''
how to override a class
class customaddEmployee(addEmployee):
    def retranslateUi(self, MainWindow):
        # to ovverride a funktion with out to write a funktion complete again
        super().retranslateUi(MainWindow)
        self.isClicked()
        self.gridLayout_2.setAlignment(QtCore.Qt.AlignmentFlag.AlignVCenter)
        self.gridLayout_2.setSpacing(40)

    def isClicked(self):
        self.cancelButton_2.clicked.connect(lambda: returnToMain(self, costomAddData(), HauptMainWindow))
'''
