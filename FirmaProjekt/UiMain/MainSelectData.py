from PyQt6 import QtCore, QtGui, QtWidgets

from FirmaProjekt.UiMain.anotherFunction import returnToMain, printTableInTableWidget
from FirmaProjekt.images import filePath
from FirmaProjekt.selectDataPyFiles.selectBirthDayAndAdressOfSomeEmployee import selectBirthDayAndAdressOfSomeEmployee
from FirmaProjekt.selectDataPyFiles.selectEmpAndMonthSalaries import selectEmpAndMonthSalaries
from FirmaProjekt.selectDataPyFiles.selectNameAllEmpInLoc import selectNameAllEmpInLoc
from FirmaProjekt.selectDataPyFiles.selectSalaries import selectSalaries
from FirmaProjekt.selectDataPyFiles.selectWithSqlCommand import selectWithSqlCommand


class selectData(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1067, 720)
        MainWindow.setMinimumSize(QtCore.QSize(0, 0))
        font = QtGui.QFont()
        font.setFamily("century gothic")
        font.setPointSize(1)
        MainWindow.setFont(font)
        # to get path of images


        imageFilePath = filePath.getFilePath()
        styleSheet = "background-image: url(" \
                     "{0}" \
                     ");\n".format(imageFilePath)
        MainWindow.setStyleSheet(styleSheet +
                                 "font-family:century gothic;\n"
                                 "font-size:24px;\n"
                                 "")

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.verticalLayout = QtWidgets.QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName("verticalLayout")
        self.frame = QtWidgets.QFrame(self.centralwidget)
        self.frame.setMinimumSize(QtCore.QSize(0, 0))
        self.frame.setToolTip("")
        self.frame.setStyleSheet(
            "background:rgba(0,0,0,0.8);\n"
                                 "border-radius:15px;\n"
                                 "\n"
                                 "\n"
                                 "")
        self.frame.setFrameShape(QtWidgets.QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QtWidgets.QFrame.Shadow.Raised)
        self.frame.setObjectName("frame")
        self.verticalLayout_2 = QtWidgets.QVBoxLayout(self.frame)
        self.verticalLayout_2.setContentsMargins(50, 0, 50, 75)
        self.verticalLayout_2.setSpacing(10)
        self.verticalLayout_2.setObjectName("verticalLayout_2")
        self.label = QtWidgets.QLabel(self.frame)
        self.label.setMinimumSize(QtCore.QSize(80, 10))
        self.label.setMaximumSize(QtCore.QSize(16777215, 75))
        self.label.setStyleSheet("color:white;\n"
                                 "background:transparent;\n"
                                 "font: 800 20pt \"Cantarell\";\n"
                                 "\n"
                                 "color: rgb(235, 226, 226);\n"
                                 "\n"
                                 "")
        self.label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.verticalLayout_2.setAlignment(QtCore.Qt.AlignmentFlag.AlignVCenter)
        self.label.setObjectName("label")
        self.verticalLayout_2.addWidget(self.label)
        self.salaries = QtWidgets.QPushButton(self.frame)
        self.salaries.setMinimumSize(QtCore.QSize(0, 60))
        self.salaries.setMaximumSize(QtCore.QSize(16777215, 16777215))
        self.salaries.setCursor(QtGui.QCursor(QtCore.Qt.CursorShape.ArrowCursor))
        self.salaries.setAcceptDrops(False)
        self.salaries.setStyleSheet("QPushButton{\n"
                                    "    font-family: \"Segoe UI\";\n"
                                    "    font-size: 12pt;\n"
                                    "    border: 1px solid;\n"
                                    "  border-color: #43093D;\n"
                                    "    border-radius: 12px; \n"
                                    "    padding-right: 12px; \n"
                                    "    padding-left: 10px;\n"
                                    "    padding-top: 5px;\n"
                                    "    padding-bottom: 5px;\n"
                                    "    background-color: rgb(76, 55, 158);\n"
                                    "    color: white;\n"
                                    "    font: bold;\n"
                                    "    width: 64px;\n"
                                    "\n"
                                    "}\n"
                                    "QPushButton:hover {\n"
                                    "    border: 1px solid;\n"
                                    "    border-radius: 12px;\n"
                                    "  background-color: rgb(52, 113, 173);\n"
                                    "}\n"
                                    "QPushButton:focus {\n"
                                    "    outline-color: transparent;\n"
                                    "    border: 2px solid;\n"
                                    "    border-color: #43093D;\n"
                                    "}\n"
                                    "QPushButton:pressed{\n"
                                    "    background-color: rgb(52, 113, 173);\n"
                                    "}\n"
                                    "QPushButton:disabled {\n"
                                    "    color: #800080;\n"
                                    "    border-color: #800080;\n"
                                    "    background-color: #800080;\n"
                                    "}")
        self.salaries.setObjectName("salaries")
        self.verticalLayout_2.addWidget(self.salaries)
        self.employeWithMonthSalarie = QtWidgets.QPushButton(self.frame)
        self.employeWithMonthSalarie.setMinimumSize(QtCore.QSize(0, 60))
        self.employeWithMonthSalarie.setMaximumSize(QtCore.QSize(16777215, 16777215))
        self.employeWithMonthSalarie.setCursor(QtGui.QCursor(QtCore.Qt.CursorShape.ArrowCursor))
        self.employeWithMonthSalarie.setToolTip("")
        self.employeWithMonthSalarie.setAutoFillBackground(False)
        self.employeWithMonthSalarie.setStyleSheet("QPushButton{\n"
                                                   "    font-family: \"Segoe UI\";\n"
                                                   "    font-size: 12pt;\n"
                                                   "    border: 1px solid;\n"
                                                   "    border-color: rgb(46, 103, 156);\n"
                                                   "    border-radius: 12px; \n"
                                                   "    padding-right: 12px; \n"
                                                   "    padding-left: 10px;\n"
                                                   "    padding-top: 5px;\n"
                                                   "    padding-bottom: 5px;\n"
                                                   "    background-color: rgb(129, 28, 69);\n"
                                                   "    color: white;\n"
                                                   "    font: bold;\n"
                                                   "    width: 64px;\n"
                                                   "}\n"
                                                   "QPushButton:hover {\n"
                                                   "    border: 1px solid;\n"
                                                   "    border-radius: 12px;\n"
                                                   "  background-color: rgb(52, 113, 173);\n"
                                                   "}\n"
                                                   "QPushButton:focus {\n"
                                                   "    outline-color: transparent;\n"
                                                   "    border: 2px solid;\n"
                                                   "    border-color: rgb(151, 195, 243);\n"
                                                   "}\n"
                                                   "QPushButton:pressed{\n"
                                                   "    background-color: rgb(52, 113, 173);\n"
                                                   "}\n"
                                                   "QPushButton:disabled {\n"
                                                   "    color: #800080;\n"
                                                   "    border-color: #800080;\n"
                                                   "    background-color: #800080;\n"
                                                   "}")
        self.employeWithMonthSalarie.setCheckable(False)
        self.employeWithMonthSalarie.setObjectName("employeWithMonthSalarie")
        self.verticalLayout_2.addWidget(self.employeWithMonthSalarie)
        self.dateAndAdressOfParticularEmployee = QtWidgets.QPushButton(self.frame)
        self.dateAndAdressOfParticularEmployee.setMinimumSize(QtCore.QSize(0, 60))
        self.dateAndAdressOfParticularEmployee.setCursor(QtGui.QCursor(QtCore.Qt.CursorShape.ArrowCursor))
        self.dateAndAdressOfParticularEmployee.setStatusTip("")
        self.dateAndAdressOfParticularEmployee.setStyleSheet("QPushButton{\n"
                                                             "    font-family: \"Segoe UI\";\n"
                                                             "    font-size: 12pt;\n"
                                                             "    border: 1px solid;\n"
                                                             "    border-color: rgb(46, 103, 156);\n"
                                                             "    border-radius: 12px; \n"
                                                             "    padding-right: 12px; \n"
                                                             "    padding-left: 10px;\n"
                                                             "    padding-top: 5px;\n"
                                                             "    padding-bottom: 5px;\n"
                                                             "    background-color: #34165A;\n"
                                                             "    color: white;\n"
                                                             "    font: bold;\n"
                                                             "    width: 64px;\n"
                                                             "}\n"
                                                             "QPushButton:hover {\n"
                                                             "    border: 1px solid;\n"
                                                             "    border-radius: 12px;\n"
                                                             "  background-color: rgb(52, 113, 173);\n"
                                                             "}\n"
                                                             "QPushButton:focus {\n"
                                                             "    outline-color: transparent;\n"
                                                             "    border: 2px solid;\n"
                                                             "    border-color: rgb(151, 195, 243);\n"
                                                             "}\n"
                                                             "QPushButton:pressed{\n"
                                                             "    background-color: rgb(52, 113, 173);\n"
                                                             "}\n"
                                                             "QPushButton:disabled {\n"
                                                             "    color: #800080;\n"
                                                             "    border-color: #800080;\n"
                                                             "    background-color: #800080;\n"
                                                             "}")
        self.dateAndAdressOfParticularEmployee.setObjectName("dateAndAdressOfParticularEmployee")
        self.verticalLayout_2.addWidget(self.dateAndAdressOfParticularEmployee)
        self.nameAllEmployeeInALocation = QtWidgets.QPushButton(self.frame)
        self.nameAllEmployeeInALocation.setMinimumSize(QtCore.QSize(0, 60))
        self.nameAllEmployeeInALocation.setStyleSheet("QPushButton{\n"
                                                      "    font-family: \"Segoe UI\";\n"
                                                      "    font-size: 12pt;\n"
                                                      "    border: 1px solid;\n"
                                                      "    border-color: rgb(46, 103, 156);\n"
                                                      "    border-radius: 12px; \n"
                                                      "    padding-right: 12px; \n"
                                                      "    padding-left: 10px;\n"
                                                      "    padding-top: 5px;\n"
                                                      "    padding-bottom: 5px;\n"
                                                      "    background-color: #34165A;\n"
                                                      "    color: white;\n"
                                                      "    font: bold;\n"
                                                      "    width: 64px;\n"
                                                      "}\n"
                                                      "QPushButton:hover {\n"
                                                      "    border: 1px solid;\n"
                                                      "    border-radius: 12px;\n"
                                                      "  background-color: rgb(52, 113, 173);\n"
                                                      "}\n"
                                                      "QPushButton:focus {\n"
                                                      "    outline-color: transparent;\n"
                                                      "    border: 2px solid;\n"
                                                      "    border-color: rgb(151, 195, 243);\n"
                                                      "}\n"
                                                      "QPushButton:pressed{\n"
                                                      "    background-color: rgb(52, 113, 173);\n"
                                                      "}\n"
                                                      "QPushButton:disabled {\n"
                                                      "    color: #800080;\n"
                                                      "    border-color: #800080;\n"
                                                      "    background-color: #800080;\n"
                                                      "}")
        self.nameAllEmployeeInALocation.setObjectName("nameAllEmployeeInALocation")
        self.verticalLayout_2.addWidget(self.nameAllEmployeeInALocation)
        self.ListsSpecialDataWithSqlCommands = QtWidgets.QPushButton(self.frame)
        self.ListsSpecialDataWithSqlCommands.setMinimumSize(QtCore.QSize(0, 60))
        self.ListsSpecialDataWithSqlCommands.setMaximumSize(QtCore.QSize(16777215, 16777215))
        self.ListsSpecialDataWithSqlCommands.setCursor(QtGui.QCursor(QtCore.Qt.CursorShape.ArrowCursor))
        self.ListsSpecialDataWithSqlCommands.setToolTip("")
        self.ListsSpecialDataWithSqlCommands.setAutoFillBackground(False)
        self.ListsSpecialDataWithSqlCommands.setStyleSheet("QPushButton{\n"
                                                           "    font-family: \"Segoe UI\";\n"
                                                           "    font-size: 12pt;\n"
                                                           "    border: 1px solid;\n"
                                                           "    border-color: rgb(46, 103, 156);\n"
                                                           "    border-radius: 12px; \n"
                                                           "    padding-right: 12px; \n"
                                                           "    padding-left: 10px;\n"
                                                           "    padding-top: 5px;\n"
                                                           "    padding-bottom: 5px;\n"
                                                           "    background-color: rgb(129, 28, 69);\n"
                                                           "    color: white;\n"
                                                           "    font: bold;\n"
                                                           "    width: 64px;\n"
                                                           "}\n"
                                                           "QPushButton:hover {\n"
                                                           "    border: 1px solid;\n"
                                                           "    border-radius: 12px;\n"
                                                           "  background-color: rgb(52, 113, 173);\n"
                                                           "}\n"
                                                           "QPushButton:focus {\n"
                                                           "    outline-color: transparent;\n"
                                                           "    border: 2px solid;\n"
                                                           "    border-color: rgb(151, 195, 243);\n"
                                                           "}\n"
                                                           "QPushButton:pressed{\n"
                                                           "    background-color: rgb(52, 113, 173);\n"
                                                           "}\n"
                                                           "QPushButton:disabled {\n"
                                                           "    color: #800080;\n"
                                                           "    border-color: #800080;\n"
                                                           "    background-color: #800080;\n"
                                                           "}")
        self.ListsSpecialDataWithSqlCommands.setCheckable(False)
        self.ListsSpecialDataWithSqlCommands.setObjectName("ListsSpecialDataWithSqlCommands")
        self.verticalLayout_2.addWidget(self.ListsSpecialDataWithSqlCommands)
        self.horizontalLayout = QtWidgets.QHBoxLayout()
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.cancelButton = QtWidgets.QPushButton(self.frame)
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
        self.horizontalLayout.addWidget(self.cancelButton, 0,
                                        QtCore.Qt.AlignmentFlag.AlignHCenter | QtCore.Qt.AlignmentFlag.AlignVCenter)
        self.verticalLayout_2.addLayout(self.horizontalLayout)
        self.verticalLayout.addWidget(self.frame)
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 1067, 36))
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
        self.label.setText(_translate("MainWindow", "Choose which data you want to list"))
        self.salaries.setText(_translate("MainWindow", "Salaries"))
        self.employeWithMonthSalarie.setText(_translate("MainWindow", "Employees with monthly salaries"))
        self.dateAndAdressOfParticularEmployee.setWhatsThis(
            _translate("MainWindow", "<html><head/><body><p>what is that</p></body></html>"))
        self.dateAndAdressOfParticularEmployee.setText(
            _translate("MainWindow", "Date of birth and address of a particular employee "))
        self.nameAllEmployeeInALocation.setText(_translate("MainWindow", "Names of all employees in a given location"))
        self.ListsSpecialDataWithSqlCommands.setText(
            _translate("MainWindow", "Lists of special data with sql commands"))
        self.cancelButton.setText(_translate("MainWindow", "cancel"))

        self.isClicked()

    def __init__(self, HauptMainWindow, Ui_MainWindow):
        self.HauptMainWindow = HauptMainWindow
        self.Ui_MainWindow = Ui_MainWindow

    def isClicked(self):
        self.cancelButton.clicked.connect(lambda: returnToMain(self, self.Ui_MainWindow, self.HauptMainWindow))
        self.salaries.clicked.connect(lambda: returnToMain(self, selectSalaries(self.HauptMainWindow,
                                                                                selectData(self.HauptMainWindow,
                                                                                           self.Ui_MainWindow)),
                                                           self.HauptMainWindow))
        self.employeWithMonthSalarie.clicked.connect(lambda: returnToMain(self, selectEmpAndMonthSalaries(
            self.HauptMainWindow, selectData(self.HauptMainWindow, self.Ui_MainWindow)), self.HauptMainWindow))
        self.dateAndAdressOfParticularEmployee.clicked.connect(lambda: returnToMain(self,
                                                                                    selectBirthDayAndAdressOfSomeEmployee(
                                                                                        self.HauptMainWindow,
                                                                                        selectData(self.HauptMainWindow,
                                                                                                   self.Ui_MainWindow)),
                                                                                    self.HauptMainWindow))
        self.nameAllEmployeeInALocation.clicked.connect(lambda: returnToMain(self,
                                                                             selectNameAllEmpInLoc(self.HauptMainWindow,
                                                                                                   selectData(
                                                                                                       self.HauptMainWindow,
                                                                                                       self.Ui_MainWindow)),
                                                                             self.HauptMainWindow))
        self.ListsSpecialDataWithSqlCommands.clicked.connect(lambda: returnToMain(self, selectWithSqlCommand(
            self.HauptMainWindow, selectData(self.HauptMainWindow, self.Ui_MainWindow)), self.HauptMainWindow))

        # self.addWorks_on.clicked.connect(self.goToAddWorks_on)
