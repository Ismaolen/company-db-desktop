from PyQt6 import QtCore, QtWidgets
from PyQt6.QtCore import QRegularExpression
from PyQt6.QtGui import QRegularExpressionValidator
from PyQt6.QtWidgets import QMessageBox

from FirmaProjekt.UiMain.anotherFunction import returnToMain, connectToDataBase


class addProjekt(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(872, 487)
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
        self.projektLocation = QtWidgets.QLineEdit(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.projektLocation.sizePolicy().hasHeightForWidth())
        self.projektLocation.setSizePolicy(sizePolicy)
        self.projektLocation.setMinimumSize(QtCore.QSize(350, 30))
        self.projektLocation.setMaximumSize(QtCore.QSize(16777215, 65))
        self.projektLocation.setStyleSheet("QLineEdit\n"
                                           "{\n"
                                           "    background:transparent;\n"
                                           "    border:none;\n"
                                           "color:white;\n"
                                           "    border-bottom:1px solid #717072;\n"
                                           "font-size:24px;\n"
                                           "}")
        self.projektLocation.setObjectName("projektLocation")
        self.gridLayout.addWidget(self.projektLocation, 5, 0, 1, 1)
        self.projektName = QtWidgets.QLineEdit(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.projektName.sizePolicy().hasHeightForWidth())
        self.projektName.setSizePolicy(sizePolicy)
        self.projektName.setMinimumSize(QtCore.QSize(350, 30))
        self.projektName.setMaximumSize(QtCore.QSize(16777215, 65))
        self.projektName.setStyleSheet("QLineEdit\n"
                                       "{\n"
                                       "    background:transparent;\n"
                                       "    border:none;\n"
                                       "color:white;\n"
                                       "    border-bottom:1px solid #717072;\n"
                                       "font-size:24px;\n"
                                       "}")
        self.projektName.setText("")
        self.projektName.setObjectName("projektName")
        self.gridLayout.addWidget(self.projektName, 3, 0, 1, 1)
        self.departmentNumber = QtWidgets.QLineEdit(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.departmentNumber.sizePolicy().hasHeightForWidth())
        self.departmentNumber.setSizePolicy(sizePolicy)
        self.departmentNumber.setMinimumSize(QtCore.QSize(350, 30))
        self.departmentNumber.setMaximumSize(QtCore.QSize(16777215, 65))
        self.departmentNumber.setStyleSheet("QLineEdit\n"
                                            "{\n"
                                            "    background:transparent;\n"
                                            "    border:none;\n"
                                            "color:white;\n"
                                            "    border-bottom:1px solid #717072;\n"
                                            "font-size:24px;\n"
                                            "}")
        #self.departmentNumber.setEchoMode(QtWidgets.QLineEdit.EchoMode.Password)
        self.departmentNumber.setObjectName("departmentNumber")
        self.gridLayout.addWidget(self.departmentNumber, 6, 0, 1, 1)
        self.label_5 = QtWidgets.QLabel(self.centralwidget)
        self.label_5.setStyleSheet("font: 800 22pt \"Cantarell\";\n"
                                   "color:#ffffff;\n"
                                   "background:transparent;")
        self.label_5.setObjectName("label_5")
        self.gridLayout.addWidget(self.label_5, 2, 0, 1, 1, QtCore.Qt.AlignmentFlag.AlignHCenter)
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
        self.gridLayout.addLayout(self.horizontalLayout, 7, 0, 1, 1)
        self.projektNumber = QtWidgets.QLineEdit(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.projektNumber.sizePolicy().hasHeightForWidth())
        self.projektNumber.setSizePolicy(sizePolicy)
        self.projektNumber.setMinimumSize(QtCore.QSize(350, 30))
        self.projektNumber.setMaximumSize(QtCore.QSize(16777215, 65))
        self.projektNumber.setStyleSheet("QLineEdit\n"
                                         "{\n"
                                         "    background:transparent;\n"
                                         "    border:none;\n"
                                         "color:white;\n"
                                         "    border-bottom:1px solid #717072;\n"
                                         "font-size:24px;\n"
                                         "}")
        self.projektNumber.setObjectName("projektNumber")
        self.gridLayout.addWidget(self.projektNumber, 4, 0, 1, 1)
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
        self.projektLocation.setPlaceholderText(_translate("MainWindow", "Project location"))
        self.projektName.setPlaceholderText(_translate("MainWindow", "Project name"))
        self.departmentNumber.setPlaceholderText(_translate("MainWindow", "Department number"))
        self.label_5.setText(_translate("MainWindow", "Please fill in all fields to add a new project"))
        self.cancelButton.setText(_translate("MainWindow", "cancel"))
        self.connectButton.setText(_translate("MainWindow", "add data"))
        self.projektNumber.setPlaceholderText(_translate("MainWindow", "Project number"))

        self.isClicked()

        self.setProjektNumberFormat()
        self.setProjektNameFormat()
        self.setDepartmentNumberFormat()
        self.setProjektLocationFormat()

    def __init__(self, HauptMainWindow, Ui_MainWindow):
        self.HauptMainWindow = HauptMainWindow
        self.Ui_MainWindow = Ui_MainWindow

    def isClicked(self):
        self.cancelButton.clicked.connect(lambda: returnToMain(self, self.Ui_MainWindow, self.HauptMainWindow))
        self.connectButton.clicked.connect(self.addProjekt)

    def setProjektNameFormat(self):
        # https://stackoverflow.com/questions/53611816/input-mask-and-validator-for-date-in-qlineedit
        # rDate = QRegularExpression("([A-Z]|[a-z]|[ä]|[Ä]|[ü]|[Ü]|[ö]|[Ö])+")
        rDate = QRegularExpression("[A-Za-zäüöÄÜÖ]*")
        valida = QRegularExpressionValidator(rDate)
        self.projektName.setValidator(valida)
        self.projektName.setMaxLength(20)

    def setProjektNumberFormat(self):
        rDate = QRegularExpression("[1-9][0-9]*")
        valida = QRegularExpressionValidator(rDate)
        self.projektNumber.setValidator(valida)
        self.projektNumber.setMaxLength(3)

    def setProjektLocationFormat(self):
        # https://stackoverflow.com/questions/53611816/input-mask-and-validator-for-date-in-qlineedit
        # rDate = QRegularExpression("([A-Z]|[a-z]|[ä]|[Ä]|[ü]|[Ü]|[ö]|[Ö])+")
        rDate = QRegularExpression("[A-Za-zäüöÄÜÖ]*")
        valida = QRegularExpressionValidator(rDate)
        self.projektLocation.setValidator(valida)
        self.projektLocation.setMaxLength(20)

    def setDepartmentNumberFormat(self):
        rDate = QRegularExpression("[1-9]")
        valida = QRegularExpressionValidator(rDate)
        self.departmentNumber.setValidator(valida)
        self.departmentNumber.setMaxLength(1)

    def addProjekt(self):
        projektName = self.projektName.text()
        projektNumber = self.projektNumber.text()
        projektLocation = self.projektLocation.text()
        departmentNumber = self.departmentNumber.text()
        db = connectToDataBase()
        cursor = db.cursor()
        print("Connected1")  # to do later for break the funktion if error habens with the connection
        sql = "INSERT INTO PROJECT VALUES(%s, %s, %s, %s)"
        values = (projektName, projektNumber, projektLocation, departmentNumber)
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

