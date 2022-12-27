from PyQt6 import QtCore, QtWidgets

from FirmaProjekt.UiMain.anotherFunction import returnToMain, printTableInTableWidget


class selectEmpAndMonthSalaries(object):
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
        self.label_5.setStyleSheet("font: 800 18pt \"Cantarell\";\n"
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
        self.showSalaries = QtWidgets.QPushButton(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Minimum, QtWidgets.QSizePolicy.Policy.Minimum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.showSalaries.sizePolicy().hasHeightForWidth())
        self.showSalaries.setSizePolicy(sizePolicy)
        self.showSalaries.setMinimumSize(QtCore.QSize(250, 40))
        self.showSalaries.setMaximumSize(QtCore.QSize(250, 80))
        self.showSalaries.setStyleSheet("QPushButton\n"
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
        self.showSalaries.setObjectName("showSalaries")
        self.horizontalLayout.addWidget(self.showSalaries)
        self.gridLayout.addLayout(self.horizontalLayout, 4, 0, 1, 1)
        self.tableWidget = QtWidgets.QTableWidget(self.centralwidget)
        self.tableWidget.setObjectName("tableWidget")
        self.tableWidget.setColumnCount(0)
        self.tableWidget.setRowCount(0)
        self.gridLayout.addWidget(self.tableWidget, 3, 0, 1, 1)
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
        self.label_5.setText(_translate("MainWindow", "List of employees with monthly salaries"))
        self.cancelButton.setText(_translate("MainWindow", "cancel"))
        self.showSalaries.setText(_translate("MainWindow", "Show"))

        self.isClicked()

    def __init__(self, HauptMainWindow, Ui_MainWindow):
        self.HauptMainWindow = HauptMainWindow
        self.Ui_MainWindow = Ui_MainWindow

    def isClicked(self):
        self.cancelButton.clicked.connect(lambda: returnToMain(self, self.Ui_MainWindow, self.HauptMainWindow))
        # we use lambda to pass parameter to the function
        self.showSalaries.clicked.connect(lambda: printTableInTableWidget(self.tableWidget, "select * from angestellte_monGehalt order by Monatliches_Gehalt desc ;"))




