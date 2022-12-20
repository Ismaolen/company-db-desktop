from PyQt6 import QtCore, QtGui, QtWidgets

from UiMain.MainSelectData import selectData
from UiMain.addData import addData
from UiMain.anotherFunction import returnToMain



class Ui_MainWindow(object):


    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1154, 675)
        MainWindow.setMinimumSize(QtCore.QSize(0, 0))
        font = QtGui.QFont()
        font.setFamily("century gothic")
        font.setPointSize(-1)
        MainWindow.setFont(font)
        MainWindow.setStyleSheet("background-image: url(C:/Users/neuronalNetwork.png);\n "
                                 # "background-repeat: no-repeat;"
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
        self.frame.setStyleSheet("background:rgba(0,0,0,0.8);\n"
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
        self.label.setObjectName("label")
        self.verticalLayout_2.addWidget(self.label)
        self.addData = QtWidgets.QPushButton(self.frame)
        self.addData.setMinimumSize(QtCore.QSize(0, 60))
        self.addData.setMaximumSize(QtCore.QSize(16777215, 16777215))
        self.addData.setCursor(QtGui.QCursor(QtCore.Qt.CursorShape.ArrowCursor))
        self.addData.setAcceptDrops(False)
        self.addData.setStyleSheet("QPushButton{\n"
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
        self.addData.setObjectName("addData")
        self.verticalLayout_2.addWidget(self.addData)
        self.selectData = QtWidgets.QPushButton(self.frame)
        self.selectData.setMinimumSize(QtCore.QSize(0, 60))
        self.selectData.setMaximumSize(QtCore.QSize(16777215, 16777215))
        self.selectData.setCursor(QtGui.QCursor(QtCore.Qt.CursorShape.ArrowCursor))
        self.selectData.setToolTip("")
        self.selectData.setAutoFillBackground(False)
        self.selectData.setStyleSheet("QPushButton{\n"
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
        self.selectData.setCheckable(False)
        self.selectData.setObjectName("selectData")
        self.verticalLayout_2.addWidget(self.selectData)
        self.removeData = QtWidgets.QPushButton(self.frame)
        self.removeData.setMinimumSize(QtCore.QSize(0, 60))
        self.removeData.setCursor(QtGui.QCursor(QtCore.Qt.CursorShape.ArrowCursor))
        self.removeData.setStatusTip("")
        self.removeData.setStyleSheet("QPushButton{\n"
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
        self.removeData.setObjectName("removeData")
        self.verticalLayout_2.addWidget(self.removeData)
        self.exitProgramm = QtWidgets.QPushButton(self.frame)
        self.exitProgramm.setMinimumSize(QtCore.QSize(0, 60))
        self.exitProgramm.setStyleSheet("QPushButton{\n"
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
        self.exitProgramm.setObjectName("exitProgramm")
        self.verticalLayout_2.addWidget(self.exitProgramm)
        self.verticalLayout.addWidget(self.frame)
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 1154, 36))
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
        self.label.setText(_translate("MainWindow", "Manage company data"))
        self.addData.setText(_translate("MainWindow", "Add new data"))
        self.selectData.setText(_translate("MainWindow", "Select existing data"))
        self.removeData.setWhatsThis(_translate("MainWindow", "<html><head/><body><p>what is that</p></body></html>"))
        self.removeData.setText(_translate("MainWindow", "Remove existing data"))
        self.exitProgramm.setText(_translate("MainWindow", "Quit program"))
        self.isClicked()

    def isClicked(self):
        # we have to call this funktion in Class
        self.addData.clicked.connect(lambda: returnToMain(self, addData(HauptMainWindow, Ui_MainWindow()), HauptMainWindow))  # in work
        self.selectData.clicked.connect(lambda: returnToMain(self, selectData(HauptMainWindow, Ui_MainWindow()), HauptMainWindow))  # in work
        # self.removeData.clicked.connect(self.openMainWindowInMainWindow)  # TODO
        self.exitProgramm.clicked.connect(app.exit)  # to exit programm


'''
class costomUi_MainWindow(Ui_MainWindow):

    def retranslateUi(self, MainWindow):
        super().retranslateUi(MainWindow)
        self.isClicked()

    def isClicked(self):
        # we have to call this funktion in Class
        self.addData.clicked.connect(lambda: returnToMain(self, costomAddData(), HauptMainWindow))  # in work
        #self.selectData.clicked.connect(lambda: returnToMain(self, costomSelectData(), HauptMainWindow))  # in work
        # self.removeData.clicked.connect(self.openMainWindowInMainWindow)  # TODO
        self.exitProgramm.clicked.connect(app.exit)  # to exit programm
'''

'''
        self.sub_window = QtWidgets.QMainWindow()
        self.ui = addData()
        self.ui.setupUi(self.sub_window)
        MainWindow.centralWidget().setVisible(False)
        MainWindow.setCentralWidget(self.sub_window)
        # MainWindow.show()
        self.sub_window.show()
        self.sub_window.show()
        # to open MainWindow out of MainWindow

        def openMainWindowOutOfMainWindow(self):
            self.sub_window = QtWidgets.QMainWindow()
            self.ui = OtherMainWindow()
            # self.ui.setupUi(self.sub_window, MainWindow)
            self.ui.setupUi(self.sub_window)
            MainWindow.hide()
            self.sub_window.show()

        def openQWidgetInMainWindow(self):
            self.sub_window = QtWidgets.QWidget()
            self.ui = Ui_Form()
            self.ui.setupUi(self.sub_window)
            MainWindow.centralWidget().setVisible(False)
            MainWindow.setCentralWidget(self.sub_window)
            self.sub_window.show()

        def openQWidgetOutOfMainWindow(self):
            self.sub_window = QtWidgets.QWidget()
            self.ui = Ui_Form()
            self.ui.setupUi(self.sub_window)
            MainWindow.hide()
            self.sub_window.show()

        def openMainWindowOutOfMainWindow(self):
            self.sub_window = QtWidgets.QMainWindow()
            self.ui = OtherMainWindow()
            # self.ui.setupUi(self.sub_window, MainWindow)
            self.ui.setupUi(self.sub_window)
            MainWindow.hide()
            self.sub_window.show()
'''

'''
# first Button: Add new data
class costomAddData(addData):
    def retranslateUi(self, MainWindow):
        super().retranslateUi(MainWindow)
        self.isClicked()

    def isClicked(self):
        self.cancelButton.clicked.connect(lambda: returnToMain(self, costomUi_MainWindow(), HauptMainWindow))
        self.addEmployee.clicked.connect(lambda: returnToMain(self, addEmployee(HauptMainWindow), HauptMainWindow))
        self.addDepartment.clicked.connect(lambda: returnToMain(self, costomAddDepartment(), HauptMainWindow))
        self.addDepartmentLocation.clicked.connect(lambda: returnToMain(self, costomaddDepartmentLocation(), HauptMainWindow))
        self.addProject.clicked.connect(lambda: returnToMain(self, costomAddProjekt(), HauptMainWindow))
        self.addWorks_on.clicked.connect(lambda: returnToMain(self, costomAddWorks_on(), HauptMainWindow))


class customaddEmployee(addEmployee):
    def retranslateUi(self, MainWindow):
        # to ovverride a funktion with out to write a funktion complete again
        super().retranslateUi(MainWindow)
        self.isClicked()
        self.gridLayout_2.setAlignment(QtCore.Qt.AlignmentFlag.AlignVCenter)
        self.gridLayout_2.setSpacing(40)

    def isClicked(self):
        self.cancelButton_2.clicked.connect(lambda: returnToMain(self, costomAddData(), HauptMainWindow))


class costomAddDepartment(addDepartment):
    def retranslateUi(self, MainWindow):
        super().retranslateUi(MainWindow)
        self.isClicked()

    def isClicked(self):
        self.cancelButton.clicked.connect(lambda: returnToMain(self, costomAddData(), HauptMainWindow))


class costomAddWorks_on(addWorks_on):
    def retranslateUi(self, MainWindow):
        super().retranslateUi(MainWindow)
        self.isClicked()

    def isClicked(self):
        self.cancelButton.clicked.connect(lambda: returnToMain(self, costomAddData(), HauptMainWindow))


class costomAddProjekt(addProjekt):

    def retranslateUi(self, MainWindow):
        super().retranslateUi(MainWindow)
        self.isClicked()

    def isClicked(self):
        self.cancelButton.clicked.connect(lambda: returnToMain(self, costomAddData(), HauptMainWindow))


class costomaddDepartmentLocation(addDepartmentLocation):

    def retranslateUi(self, MainWindow):
        super().retranslateUi(MainWindow)
        self.isClicked()

    def isClicked(self):
        self.cancelButton.clicked.connect(lambda: returnToMain(self, costomAddData(), HauptMainWindow))


# second Button: select existing data
class costomSelectData(selectData):

    def retranslateUi(self, MainWindow):
        super().retranslateUi(MainWindow)
        self.isClicked()
        self.verticalLayout_2.setAlignment(QtCore.Qt.AlignmentFlag.AlignVCenter)

    def isClicked(self):
        self.cancelButton.clicked.connect(lambda: returnToMain(self, costomUi_MainWindow(), HauptMainWindow))
        self.salaries.clicked.connect(lambda: returnToMain(self, costomSelectSalaries(), HauptMainWindow))
        # self.addEmployee.clicked.connect(self.goToAddEmployee)
        # self.addDepartment.clicked.connect(self.goToAddDepartment)
        # self.addDepartmentLocation.clicked.connect(self.goToAddDepartmentLocation)
        # self.addProject.clicked.connect(self.goToAddProjekt)
        # self.addWorks_on.clicked.connect(self.goToAddWorks_on)

class costomSelectSalaries(selectSalaries):

    def retranslateUi(self, MainWindow):
        super().retranslateUi(MainWindow)
        self.isClicked()

    def isClicked(self):
        self.cancelButton.clicked.connect(lambda: returnToMain(self, costomSelectData(), HauptMainWindow))
        # we use lambda to pass parameter to the function
        self.showSalaries.clicked.connect(lambda: printTableInTableWidget(self.tableWidget))



'''



'''
class Helpernds(object):
    # Subtraction function
    def openMainWindowOutOfMainWindow(self):
        self.sub_window = QtWidgets.QMainWindow()
        self.ui = OtherMainWindow()
        # self.ui.setupUi(self.sub_window, MainWindow)
        self.ui.setupUi(self.sub_window)
        MainWindow.hide()
        self.sub_window.show()
'''

if __name__ == "__main__":
    import sys

    app = QtWidgets.QApplication(sys.argv)
    HauptMainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(HauptMainWindow)
    HauptMainWindow.show()
    sys.exit(app.exec())
