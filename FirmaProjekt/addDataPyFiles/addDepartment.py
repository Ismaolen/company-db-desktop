from PyQt6 import QtCore, QtWidgets
from UiMain.anotherFunction import returnToMain


class addDepartment(object):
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
        self.managerSnn = QtWidgets.QLineEdit(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.managerSnn.sizePolicy().hasHeightForWidth())
        self.managerSnn.setSizePolicy(sizePolicy)
        self.managerSnn.setMinimumSize(QtCore.QSize(350, 30))
        self.managerSnn.setMaximumSize(QtCore.QSize(16777215, 65))
        self.managerSnn.setStyleSheet("QLineEdit\n"
                                      "{\n"
                                      "    background:transparent;\n"
                                      "    border:none;\n"
                                      "color:white;\n"
                                      "    border-bottom:1px solid #717072;\n"
                                      "font-size:24px;\n"
                                      "}")
        self.managerSnn.setObjectName("managerSnn")
        self.gridLayout.addWidget(self.managerSnn, 5, 0, 1, 1)
        self.departmentName = QtWidgets.QLineEdit(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.departmentName.sizePolicy().hasHeightForWidth())
        self.departmentName.setSizePolicy(sizePolicy)
        self.departmentName.setMinimumSize(QtCore.QSize(350, 30))
        self.departmentName.setMaximumSize(QtCore.QSize(16777215, 65))
        self.departmentName.setStyleSheet("QLineEdit\n"
                                          "{\n"
                                          "    background:transparent;\n"
                                          "    border:none;\n"
                                          "color:white;\n"
                                          "    border-bottom:1px solid #717072;\n"
                                          "font-size:24px;\n"
                                          "}")
        self.departmentName.setText("")
        self.departmentName.setObjectName("departmentName")
        self.gridLayout.addWidget(self.departmentName, 3, 0, 1, 1)
        self.mgrStartDate = QtWidgets.QLineEdit(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.mgrStartDate.sizePolicy().hasHeightForWidth())
        self.mgrStartDate.setSizePolicy(sizePolicy)
        self.mgrStartDate.setMinimumSize(QtCore.QSize(350, 30))
        self.mgrStartDate.setMaximumSize(QtCore.QSize(16777215, 65))
        self.mgrStartDate.setStyleSheet("QLineEdit\n"
                                        "{\n"
                                        "    background:transparent;\n"
                                        "    border:none;\n"
                                        "color:white;\n"
                                        "    border-bottom:1px solid #717072;\n"
                                        "font-size:24px;\n"
                                        "}")
        self.mgrStartDate.setEchoMode(QtWidgets.QLineEdit.EchoMode.Password)
        self.mgrStartDate.setObjectName("mgrStartDate")
        self.gridLayout.addWidget(self.mgrStartDate, 6, 0, 1, 1)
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
        self.dpartmentNumber = QtWidgets.QLineEdit(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.dpartmentNumber.sizePolicy().hasHeightForWidth())
        self.dpartmentNumber.setSizePolicy(sizePolicy)
        self.dpartmentNumber.setMinimumSize(QtCore.QSize(350, 30))
        self.dpartmentNumber.setMaximumSize(QtCore.QSize(16777215, 65))
        self.dpartmentNumber.setStyleSheet("QLineEdit\n"
                                           "{\n"
                                           "    background:transparent;\n"
                                           "    border:none;\n"
                                           "color:white;\n"
                                           "    border-bottom:1px solid #717072;\n"
                                           "font-size:24px;\n"
                                           "}")
        self.dpartmentNumber.setObjectName("dpartmentNumber")
        self.gridLayout.addWidget(self.dpartmentNumber, 4, 0, 1, 1)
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
        self.managerSnn.setPlaceholderText(_translate("MainWindow", "Manager SSN"))
        self.departmentName.setPlaceholderText(_translate("MainWindow", "Department name"))
        self.mgrStartDate.setPlaceholderText(_translate("MainWindow", "Manager start date"))
        self.label_5.setText(_translate("MainWindow", "Please fill in all fields to add a new department"))
        self.cancelButton.setText(_translate("MainWindow", "cancel"))
        self.connectButton.setText(_translate("MainWindow", "Add data"))
        self.dpartmentNumber.setPlaceholderText(_translate("MainWindow", "Department number"))

        self.isClicked()

    # define a constructor
    def __init__(self, HauptMainWindow, Ui_MainWindow):
        self.HauptMainWindow = HauptMainWindow
        self.Ui_MainWindow = Ui_MainWindow

    def isClicked(self):
        self.cancelButton.clicked.connect(lambda: returnToMain(self, self.Ui_MainWindow, self.HauptMainWindow))



'''
class costomAddDepartment(addDepartment):
    def retranslateUi(self, MainWindow):
        super().retranslateUi(MainWindow)
        self.isClicked()

    def isClicked(self):
        self.cancelButton.clicked.connect(lambda: returnToMain(self, costomAddData(), HauptMainWindow))
'''