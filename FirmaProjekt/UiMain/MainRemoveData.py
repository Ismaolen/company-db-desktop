from PyQt6 import QtCore, QtGui, QtWidgets

from FirmaProjekt.UiMain.anotherFunction import returnToMain
from FirmaProjekt.images import filePath
from FirmaProjekt.removeDataPyFiles.removeAnotherData import removeAnotherData
from FirmaProjekt.removeDataPyFiles.removeDepartment import removeDepartment
from FirmaProjekt.removeDataPyFiles.removeEmployee import removeEmployee


class MainRemoveData(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(848, 538)
        MainWindow.setMinimumSize(QtCore.QSize(0, 0))
        font = QtGui.QFont()
        font.setFamily("century gothic")
        font.setPointSize(1)
        MainWindow.setFont(font)

        # to get path of images
        imageFilePath = filePath.getFilePath()
        styleSheet = "background-image: url(" \
                     "{0}" \
                     ");\n" \
                     "font-family: century gothic;\n" \
                     "font-size:24px;\n".format(imageFilePath)

        MainWindow.setStyleSheet(styleSheet)

        MainWindow.setStyleSheet(styleSheet)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.verticalLayout = QtWidgets.QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName("verticalLayout")
        self.frame = QtWidgets.QFrame(self.centralwidget)
        self.frame.setMinimumSize(QtCore.QSize(0, 0))
        self.frame.setToolTip("")

        # to get path of images
        imageFilePath = filePath.getFilePath()
        styleSheet = "background-image: url(" \
                     "{0}" \
                     ");\n" \
                     "background:rgba(0,0,0,0.8);\n" \
                     "border-radius:15px;\n".format(imageFilePath)

        MainWindow.setStyleSheet(styleSheet)
        self.frame.setStyleSheet("background-image: url(/home/ismail/Schreibtisch/semester/datenbanken/projekt"
                                 "/manage_company/FirmaProjekt/images/neuronalNetwork.png);\n "
                                 "background:rgba(0,0,0,0.8);\n"
                                 "border-radius:15px;\n")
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
        self.deleteEmploye = QtWidgets.QPushButton(self.frame)
        self.deleteEmploye.setMinimumSize(QtCore.QSize(0, 60))
        self.deleteEmploye.setMaximumSize(QtCore.QSize(16777215, 16777215))
        self.deleteEmploye.setCursor(QtGui.QCursor(QtCore.Qt.CursorShape.ArrowCursor))
        self.deleteEmploye.setAcceptDrops(False)
        self.deleteEmploye.setStyleSheet("QPushButton{\n"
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
        self.deleteEmploye.setObjectName("deleteEmploye")
        self.verticalLayout_2.addWidget(self.deleteEmploye)
        self.deleteDepartment = QtWidgets.QPushButton(self.frame)
        self.deleteDepartment.setMinimumSize(QtCore.QSize(0, 60))
        self.deleteDepartment.setMaximumSize(QtCore.QSize(16777215, 16777215))
        self.deleteDepartment.setCursor(QtGui.QCursor(QtCore.Qt.CursorShape.ArrowCursor))
        self.deleteDepartment.setToolTip("")
        self.deleteDepartment.setAutoFillBackground(False)
        self.deleteDepartment.setStyleSheet("QPushButton{\n"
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
        self.deleteDepartment.setCheckable(False)
        self.deleteDepartment.setObjectName("deleteDepartment")
        self.verticalLayout_2.addWidget(self.deleteDepartment)
        self.deleteAnotherData = QtWidgets.QPushButton(self.frame)
        self.deleteAnotherData.setMinimumSize(QtCore.QSize(0, 60))
        self.deleteAnotherData.setCursor(QtGui.QCursor(QtCore.Qt.CursorShape.ArrowCursor))
        self.deleteAnotherData.setStatusTip("")
        self.deleteAnotherData.setStyleSheet("QPushButton{\n"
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
        self.deleteAnotherData.setObjectName("deleteAnotherData")
        self.verticalLayout_2.addWidget(self.deleteAnotherData)
        self.cancelButton = QtWidgets.QPushButton(self.frame)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Maximum, QtWidgets.QSizePolicy.Policy.Minimum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.cancelButton.sizePolicy().hasHeightForWidth())
        self.cancelButton.setSizePolicy(sizePolicy)
        self.cancelButton.setMinimumSize(QtCore.QSize(250, 40))
        self.cancelButton.setMaximumSize(QtCore.QSize(16777215, 50))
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
        self.verticalLayout_2.addWidget(self.cancelButton, 0, QtCore.Qt.AlignmentFlag.AlignHCenter)
        self.verticalLayout.addWidget(self.frame)
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 848, 33))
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
        self.label.setText(_translate("MainWindow", "Choose which data you want to remove"))
        self.deleteEmploye.setText(_translate("MainWindow", "Employee"))
        self.deleteDepartment.setText(_translate("MainWindow", "Department"))
        self.deleteAnotherData.setWhatsThis(
            _translate("MainWindow", "<html><head/><body><p>what is that</p></body></html>"))
        self.deleteAnotherData.setText(_translate("MainWindow", "Another data"))
        self.cancelButton.setText(_translate("MainWindow", "cancel"))

        self.isClicked()

    def __init__(self, HauptMainWindow, Ui_MainWindow):
        self.HauptMainWindow = HauptMainWindow
        self.Ui_MainWindow = Ui_MainWindow

    def isClicked(self):
        self.cancelButton.clicked.connect(lambda: returnToMain(self, self.Ui_MainWindow, self.HauptMainWindow))
        self.deleteEmploye.clicked.connect(lambda: returnToMain(self, removeEmployee(self.HauptMainWindow,
                                                                                     MainRemoveData(
                                                                                         self.HauptMainWindow,
                                                                                         self.Ui_MainWindow)),
                                                                self.HauptMainWindow))
        self.deleteDepartment.clicked.connect(lambda: returnToMain(self, removeDepartment(self.HauptMainWindow,
                                                                                          MainRemoveData(
                                                                                              self.HauptMainWindow,
                                                                                              self.Ui_MainWindow)),
                                                                   self.HauptMainWindow))
        self.deleteAnotherData.clicked.connect(lambda: returnToMain(self, removeAnotherData(self.HauptMainWindow,
                                                                                           MainRemoveData(
                                                                                               self.HauptMainWindow,
                                                                                               self.Ui_MainWindow)),
                                                                   self.HauptMainWindow))

        '''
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
        '''
