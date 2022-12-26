from PyQt6 import QtCore, QtGui, QtWidgets
from FirmaProjekt.UiMain.anotherFunction import returnToMain
from FirmaProjekt.addDataPyFiles.addDepartment import addDepartment
from FirmaProjekt.addDataPyFiles.addDepartmentLocation import addDepartmentLocation
from FirmaProjekt.addDataPyFiles.addEmployee import addEmployee
from FirmaProjekt.addDataPyFiles.addProjekt import addProjekt
from FirmaProjekt.addDataPyFiles.addWorks_on import addWorks_on
from FirmaProjekt.images import filePath


class addData(object):
    # if we change the Ui we delete this funktion and paste the neu funktion
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1125, 611)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Maximum, QtWidgets.QSizePolicy.Policy.Maximum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(MainWindow.sizePolicy().hasHeightForWidth())
        MainWindow.setSizePolicy(sizePolicy)
        # to get path of images
        imageFilePath = filePath.getFilePath()
        styleSheet = "background-image: url(" \
                     "{0}" \
                     ");\n".format(imageFilePath)
        MainWindow.setStyleSheet(styleSheet +
                                 "    background:rgba(0,0,0,0.5);\n"
                                 "border-radius:15px;\n"
                                 "QLineEdit\n"
                                 "{\n"
                                 "    background:transparent;\n"
                                 "    border:none;\n"
                                 "color:white;\n"
                                 "    border-bottom:1px solid #717072;\n"
                                 "font-size:24px;url(:/home/ismail/Schreibtisch/manage_company/FirmaProjekt/images"
                                 "/neuronalNetwork.png)\n "
                                 "}")
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.verticalLayout = QtWidgets.QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName("verticalLayout")
        self.gridLayout = QtWidgets.QGridLayout()
        self.gridLayout.setSizeConstraint(QtWidgets.QLayout.SizeConstraint.SetDefaultConstraint)
        self.gridLayout.setObjectName("gridLayout")
        self.addDepartment = QtWidgets.QPushButton(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.addDepartment.sizePolicy().hasHeightForWidth())
        self.addDepartment.setSizePolicy(sizePolicy)
        self.addDepartment.setMinimumSize(QtCore.QSize(0, 60))
        self.addDepartment.setMaximumSize(QtCore.QSize(16777215, 70))
        self.addDepartment.setCursor(QtGui.QCursor(QtCore.Qt.CursorShape.ArrowCursor))
        self.addDepartment.setAcceptDrops(False)
        self.addDepartment.setStyleSheet("QPushButton{\n"
                                         "    font-family: \"Segoe UI\";\n"
                                         "    font-size: 16pt;\n"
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
        self.addDepartment.setObjectName("addDepartment")
        self.gridLayout.addWidget(self.addDepartment, 7, 0, 1, 1)
        self.addEmployee = QtWidgets.QPushButton(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.addEmployee.sizePolicy().hasHeightForWidth())
        self.addEmployee.setSizePolicy(sizePolicy)
        self.addEmployee.setMinimumSize(QtCore.QSize(350, 50))
        self.addEmployee.setMaximumSize(QtCore.QSize(16777215, 70))
        self.addEmployee.setCursor(QtGui.QCursor(QtCore.Qt.CursorShape.ArrowCursor))
        self.addEmployee.setAcceptDrops(False)
        self.addEmployee.setStyleSheet("QPushButton{\n"
                                       "    font-family: \"Segoe UI\";\n"
                                       "    font-size: 16pt;\n"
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
        self.addEmployee.setObjectName("addEmployee")
        self.gridLayout.addWidget(self.addEmployee, 6, 0, 1, 1)
        self.addWorks_on = QtWidgets.QPushButton(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.addWorks_on.sizePolicy().hasHeightForWidth())
        self.addWorks_on.setSizePolicy(sizePolicy)
        self.addWorks_on.setMinimumSize(QtCore.QSize(0, 60))
        self.addWorks_on.setMaximumSize(QtCore.QSize(16777215, 70))
        self.addWorks_on.setCursor(QtGui.QCursor(QtCore.Qt.CursorShape.ArrowCursor))
        self.addWorks_on.setAcceptDrops(False)
        self.addWorks_on.setStyleSheet("QPushButton{\n"
                                       "    font-family: \"Segoe UI\";\n"
                                       "    font-size: 16pt;\n"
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
        self.addWorks_on.setObjectName("addWorks_on")
        self.gridLayout.addWidget(self.addWorks_on, 11, 0, 1, 1)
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
        self.gridLayout.addLayout(self.horizontalLayout, 14, 0, 1, 1)
        self.addProject = QtWidgets.QPushButton(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.addProject.sizePolicy().hasHeightForWidth())
        self.addProject.setSizePolicy(sizePolicy)
        self.addProject.setMinimumSize(QtCore.QSize(0, 60))
        self.addProject.setMaximumSize(QtCore.QSize(16777215, 70))
        self.addProject.setCursor(QtGui.QCursor(QtCore.Qt.CursorShape.ArrowCursor))
        self.addProject.setAcceptDrops(False)
        self.addProject.setStyleSheet("QPushButton{\n"
                                      "    font-family: \"Segoe UI\";\n"
                                      "    font-size: 16pt;\n"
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
        self.addProject.setObjectName("addProject")
        self.gridLayout.addWidget(self.addProject, 12, 0, 1, 1)
        self.label_5 = QtWidgets.QLabel(self.centralwidget)
        self.label_5.setStyleSheet("font: 800 25pt \"Cantarell\";\n"
                                   "color:#ffffff;\n"
                                   "background:transparent;")
        self.label_5.setObjectName("label_5")
        self.gridLayout.addWidget(self.label_5, 2, 0, 1, 1, QtCore.Qt.AlignmentFlag.AlignHCenter)
        self.addDepartmentLocation = QtWidgets.QPushButton(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.addDepartmentLocation.sizePolicy().hasHeightForWidth())
        self.addDepartmentLocation.setSizePolicy(sizePolicy)
        self.addDepartmentLocation.setMinimumSize(QtCore.QSize(0, 60))
        self.addDepartmentLocation.setMaximumSize(QtCore.QSize(16777215, 70))
        self.addDepartmentLocation.setCursor(QtGui.QCursor(QtCore.Qt.CursorShape.ArrowCursor))
        self.addDepartmentLocation.setAcceptDrops(False)
        self.addDepartmentLocation.setStyleSheet("QPushButton{\n"
                                                 "    font-family: \"Segoe UI\";\n"
                                                 "    font-size: 16pt;\n"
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
        self.addDepartmentLocation.setObjectName("addDepartmentLocation")
        self.gridLayout.addWidget(self.addDepartmentLocation, 13, 0, 1, 1)
        self.verticalLayout.addLayout(self.gridLayout)
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 1125, 21))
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
        self.addDepartment.setText(_translate("MainWindow", "Department"))
        self.addEmployee.setText(_translate("MainWindow", "Employee"))
        self.addWorks_on.setText(_translate("MainWindow", "Works_on"))
        self.cancelButton.setText(_translate("MainWindow", "cancel"))
        self.addProject.setText(_translate("MainWindow", "Project"))
        self.label_5.setText(_translate("MainWindow", "Select what you want to add"))
        self.addDepartmentLocation.setText(_translate("MainWindow", "Department Location"))

        self.isClicked()

    def __init__(self, HauptMainWindow, Ui_MainWindow):
        self.HauptMainWindow = HauptMainWindow
        self.Ui_MainWindow = Ui_MainWindow

    def isClicked(self):
        self.cancelButton.clicked.connect(lambda: returnToMain(self, self.Ui_MainWindow, self.HauptMainWindow))
        self.addEmployee.clicked.connect(lambda: returnToMain(self, addEmployee(self.HauptMainWindow,
                                                                                addData(self.HauptMainWindow,
                                                                                        self.Ui_MainWindow)),
                                                              self.HauptMainWindow))
        self.addDepartment.clicked.connect(lambda: returnToMain(self, addDepartment(self.HauptMainWindow,
                                                                                    addData(self.HauptMainWindow,
                                                                                            self.Ui_MainWindow)),
                                                                self.HauptMainWindow))
        self.addDepartmentLocation.clicked.connect(lambda: returnToMain(self,
                                                                        addDepartmentLocation(self.HauptMainWindow,
                                                                                              addData(
                                                                                                  self.HauptMainWindow,
                                                                                                  self.Ui_MainWindow)),
                                                                        self.HauptMainWindow))
        self.addProject.clicked.connect(lambda: returnToMain(self, addProjekt(self.HauptMainWindow,
                                                                              addData(self.HauptMainWindow,
                                                                                      self.Ui_MainWindow)),
                                                             self.HauptMainWindow))
        self.addWorks_on.clicked.connect(lambda: returnToMain(self, addWorks_on(self.HauptMainWindow,
                                                                                addData(self.HauptMainWindow,
                                                                                        self.Ui_MainWindow)),
                                                              self.HauptMainWindow))
