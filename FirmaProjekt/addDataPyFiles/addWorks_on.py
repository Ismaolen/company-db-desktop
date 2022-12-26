from PyQt6 import QtCore, QtWidgets
from PyQt6.QtCore import QRegularExpression
from PyQt6.QtGui import QRegularExpressionValidator
from PyQt6.QtWidgets import QMessageBox

from FirmaProjekt.UiMain.anotherFunction import returnToMain, connectToDataBase


class addWorks_on(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(872, 411)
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
        self.verticalLayout = QtWidgets.QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName("verticalLayout")
        self.gridLayout = QtWidgets.QGridLayout()
        self.gridLayout.setSizeConstraint(QtWidgets.QLayout.SizeConstraint.SetDefaultConstraint)
        self.gridLayout.setObjectName("gridLayout")
        self.label_5 = QtWidgets.QLabel(self.centralwidget)
        self.label_5.setStyleSheet("font: 800 22pt \"Cantarell\";\n"
                                   "color:#ffffff;\n"
                                   "background:transparent;")
        self.label_5.setObjectName("label_5")
        self.gridLayout.addWidget(self.label_5, 2, 0, 1, 1, QtCore.Qt.AlignmentFlag.AlignHCenter)
        self.hours = QtWidgets.QLineEdit(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.hours.sizePolicy().hasHeightForWidth())
        self.hours.setSizePolicy(sizePolicy)
        self.hours.setMinimumSize(QtCore.QSize(350, 30))
        self.hours.setMaximumSize(QtCore.QSize(16777215, 65))
        self.hours.setStyleSheet("QLineEdit\n"
                                 "{\n"
                                 "    background:transparent;\n"
                                 "    border:none;\n"
                                 "color:white;\n"
                                 "    border-bottom:1px solid #717072;\n"
                                 "font-size:24px;\n"
                                 "}")
        self.hours.setObjectName("hours")
        self.gridLayout.addWidget(self.hours, 5, 0, 1, 1)
        self.employeeSsn = QtWidgets.QLineEdit(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.employeeSsn.sizePolicy().hasHeightForWidth())
        self.employeeSsn.setSizePolicy(sizePolicy)
        self.employeeSsn.setMinimumSize(QtCore.QSize(350, 30))
        self.employeeSsn.setMaximumSize(QtCore.QSize(16777215, 65))
        self.employeeSsn.setStyleSheet("QLineEdit\n"
                                       "{\n"
                                       "    background:transparent;\n"
                                       "    border:none;\n"
                                       "color:white;\n"
                                       "    border-bottom:1px solid #717072;\n"
                                       "font-size:24px;\n"
                                       "}")
        self.employeeSsn.setText("")
        self.employeeSsn.setObjectName("employeeSsn")
        self.gridLayout.addWidget(self.employeeSsn, 3, 0, 1, 1)
        self.horizontalLayout = QtWidgets.QHBoxLayout()
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.cancelButton = QtWidgets.QPushButton(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Maximum, QtWidgets.QSizePolicy.Policy.Minimum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.cancelButton.sizePolicy().hasHeightForWidth())
        self.cancelButton.setSizePolicy(sizePolicy)
        self.cancelButton.setMinimumSize(QtCore.QSize(250, 40))
        self.cancelButton.setMaximumSize(QtCore.QSize(16777215, 80))
        self.cancelButton.setStyleSheet("QPushButton\n"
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
        self.cancelButton.setObjectName("cancelButton")
        self.horizontalLayout.addWidget(self.cancelButton, 0, QtCore.Qt.AlignmentFlag.AlignTop)
        self.connectButton = QtWidgets.QPushButton(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Minimum, QtWidgets.QSizePolicy.Policy.Minimum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.connectButton.sizePolicy().hasHeightForWidth())
        self.connectButton.setSizePolicy(sizePolicy)
        self.connectButton.setMinimumSize(QtCore.QSize(250, 40))
        self.connectButton.setMaximumSize(QtCore.QSize(250, 80))
        self.connectButton.setStyleSheet("QPushButton\n"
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
        self.connectButton.setObjectName("connectButton")
        self.horizontalLayout.addWidget(self.connectButton, 0, QtCore.Qt.AlignmentFlag.AlignTop)
        self.gridLayout.addLayout(self.horizontalLayout, 6, 0, 1, 1)
        self.projectNumber = QtWidgets.QLineEdit(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.projectNumber.sizePolicy().hasHeightForWidth())
        self.projectNumber.setSizePolicy(sizePolicy)
        self.projectNumber.setMinimumSize(QtCore.QSize(350, 30))
        self.projectNumber.setMaximumSize(QtCore.QSize(16777215, 65))
        self.projectNumber.setStyleSheet("QLineEdit\n"
                                         "{\n"
                                         "    background:transparent;\n"
                                         "    border:none;\n"
                                         "color:white;\n"
                                         "    border-bottom:1px solid #717072;\n"
                                         "font-size:24px;\n"
                                         "}")
        self.projectNumber.setObjectName("projectNumber")
        self.gridLayout.addWidget(self.projectNumber, 4, 0, 1, 1)
        self.verticalLayout.addLayout(self.gridLayout)
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 872, 21))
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
        self.label_5.setText(_translate("MainWindow", "Please fill in all fields to add a new Works_ON"))
        self.hours.setPlaceholderText(_translate("MainWindow", "Hours"))
        self.employeeSsn.setPlaceholderText(_translate("MainWindow", "Employee SSN"))
        self.cancelButton.setText(_translate("MainWindow", "cancel"))
        self.connectButton.setText(_translate("MainWindow", "Add data"))
        self.projectNumber.setPlaceholderText(_translate("MainWindow", "Project number"))
        self.isClicked()
        self.setEmployeeSSNFormat()
        self.setProjektNumberFormat()
        self.setHoursFormat()

    def __init__(self, HauptMainWindow, Ui_MainWindow):
        self.HauptMainWindow = HauptMainWindow
        self.Ui_MainWindow = Ui_MainWindow

    def isClicked(self):
        self.cancelButton.clicked.connect(lambda: returnToMain(self, self.Ui_MainWindow, self.HauptMainWindow))
        self.connectButton.clicked.connect(self.addWorksOn)

    def setEmployeeSSNFormat(self):
        rDate = QRegularExpression("[1-9][0-9]*")
        valida = QRegularExpressionValidator(rDate)
        self.employeeSsn.setValidator(valida)
        self.employeeSsn.setMaxLength(9)

    def setProjektNumberFormat(self):
        rDate = QRegularExpression("[1-9][0-9]*")
        valida = QRegularExpressionValidator(rDate)
        self.projectNumber.setValidator(valida)
        self.projectNumber.setMaxLength(3)

    def setHoursFormat(self):
        rDate = QRegularExpression("([1-9])([0-9])[.]([0-9])")
        valida = QRegularExpressionValidator(rDate)
        self.hours.setValidator(valida)
        self.hours.setMaxLength(4)

    def addWorksOn(self):
        employeeSsn = self.employeeSsn.text()
        projectNumber = self.projectNumber.text()
        hours = self.hours.text()
        db = connectToDataBase()
        cursor = db.cursor()
        print("Connected1")  # to do later for break the funktion if error habens with the connection
        sql = "INSERT INTO WORKS_ON VALUES(%s, %s, %s)"
        values = (employeeSsn, projectNumber, hours)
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


'''
class costomAddWorks_on(addWorks_on):
    def retranslateUi(self, MainWindow):
        super().retranslateUi(MainWindow)
        self.isClicked()

    def isClicked(self):
        self.cancelButton.clicked.connect(lambda: returnToMain(self, costomAddData(), HauptMainWindow))
'''
