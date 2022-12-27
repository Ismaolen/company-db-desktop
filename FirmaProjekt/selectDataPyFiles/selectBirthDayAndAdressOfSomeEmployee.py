from PyQt6 import QtCore, QtGui, QtWidgets
from PyQt6.QtCore import QRegularExpression
from PyQt6.QtGui import QRegularExpressionValidator
from PyQt6.QtWidgets import QMessageBox

from FirmaProjekt.UiMain.anotherFunction import printTableInTableWidget, returnToMain, connectToDataBase, \
    setTableStayle, defineRowsAndColumnsNum, printRowsAndColumnsInTable, getRowsAndColumns


class selectBirthDayAndAdressOfSomeEmployee(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(905, 517)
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
        self.tableWidget = QtWidgets.QTableWidget(self.centralwidget)
        self.tableWidget.setStyleSheet("color:rgb(0, 0, 0);\n"
                                       "background-color: rgb(255, 255, 255);\n"
                                       "font:  35pt \\\"Cantarell\\\";\n"
                                       "\n"
                                       "")
        self.tableWidget.setObjectName("tableWidget")
        self.tableWidget.setColumnCount(0)
        self.tableWidget.setRowCount(0)
        self.gridLayout.addWidget(self.tableWidget, 4, 0, 1, 1)
        self.label_5 = QtWidgets.QLabel(self.centralwidget)
        self.label_5.setStyleSheet("font: 800 20pt \"Cantarell\";\n"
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
        self.gridLayout.addLayout(self.horizontalLayout, 5, 0, 1, 1)
        self.lineEdit = QtWidgets.QLineEdit(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.lineEdit.sizePolicy().hasHeightForWidth())
        self.lineEdit.setSizePolicy(sizePolicy)
        self.lineEdit.setMinimumSize(QtCore.QSize(350, 40))
        self.lineEdit.setMaximumSize(QtCore.QSize(16777215, 65))
        self.lineEdit.setStyleSheet("QLineEdit\n"
                                    "{\n"
                                    "    background:transparent;\n"
                                    "    border:none;\n"
                                    "color:white;\n"
                                    "    border-bottom:1px solid #717072;\n"
                                    "font-size:24px;\n"
                                    "}")
        self.lineEdit.setObjectName("lineEdit")
        self.gridLayout.addWidget(self.lineEdit, 3, 0, 1, 1,
                                  QtCore.Qt.AlignmentFlag.AlignHCenter | QtCore.Qt.AlignmentFlag.AlignVCenter)
        self.verticalLayout.addLayout(self.gridLayout)
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 905, 21))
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
        self.label_5.setText(_translate("MainWindow", "List of date of birth and address of a particular employee"))
        self.cancelButton.setText(_translate("MainWindow", "cancel"))
        self.showSalaries.setText(_translate("MainWindow", "Show Salaries"))
        self.lineEdit.setPlaceholderText(_translate("MainWindow", "Add employee name"))
        self.isClicked()
        self.setEmployNameFormat()

    def __init__(self, HauptMainWindow, Ui_MainWindow):
        self.HauptMainWindow = HauptMainWindow
        self.Ui_MainWindow = Ui_MainWindow

    def isClicked(self):
        self.cancelButton.clicked.connect(lambda: returnToMain(self, self.Ui_MainWindow, self.HauptMainWindow))
        # we use lambda to pass parameter to the function
        self.showSalaries.clicked.connect(self.ShowDataASpecificEmployee)

    def ShowDataASpecificEmployee(self):
        setTableStayle(self.tableWidget)
        # check if input are empty
        if self.lineEdit.text() == '':
            self.msg = QMessageBox()
            self.msg.setIcon(QMessageBox.Icon.Critical)
            self.msg.setWindowTitle("DataBase Error")
            self.msg.setText("No input has been actuated.")
            self.msg.setStyleSheet(
                "color:white;\n"
                "border-bottom:1px solid #717072;\n"
                "font-size:20px;\n"
                "button { width:580px; display: inline-block; }"
            )
            self.msg.show()
            self.lineEdit.clear()
            self.tableWidget.clear()
            self.tableWidget.setRowCount(0)
            self.tableWidget.setColumnCount(0)
            return

        SqlCommand = "select BDATE as Birthday, ADDRESS as Adress from EMPLOYEE where FNAME = '{0}';".format(
            self.lineEdit.text())
        print(SqlCommand)
        db = connectToDataBase()
        cursor = db.cursor()
        cursorToCheckError = db.cursor()
        print("Connected")  # to do later for break the funktion if error habens with the connection
        try:
            cursor.execute(SqlCommand)  # to do the sql command
            db.commit()
            cursorToCheckError.execute(SqlCommand)
            db.commit()
        except:
            #
            self.msg = QMessageBox()
            self.msg.setIcon(QMessageBox.Icon.Critical)
            self.msg.setWindowTitle("DataBase Error")
            self.msg.setText(db.error())
            self.msg.setStyleSheet(
                "color:white;\n"
                "border-bottom:1px solid #717072;\n"
                "font-size:20px;\n"
                "button { width:580px; display: inline-block; }"
            )
            self.msg.show()
            self.lineEdit.clear()
            self.tableWidget.clear()
            self.tableWidget.setRowCount(0)
            self.tableWidget.setColumnCount(0)
            db.close()
            return

        # to check if select data are empyte: to check if empyte we have to use second cursor. when we use
        # cursor.fetchall() then well cursor be empyte wir könne cursor.fetch nur einmal nutzen dannach wird cursor
        # leer deshalb benötigen wir in dem Fall ein zweiten cursor um zu sie zu überprüfen ob diese leer sind oder
        # nicht.
        result = cursorToCheckError.fetchone()
        if result is None:
            self.msg = QMessageBox()
            self.msg.setIcon(QMessageBox.Icon.Warning)
            self.msg.setWindowTitle("DataBase Error")
            self.msg.setText("The entered name : '{0}' does not exist in the database.".format(self.lineEdit.text()))
            self.msg.setStyleSheet(
                "color:white;\n"
                "border-bottom:1px solid #717072;\n"
                "font-size:20px;\n"
                "button { width:580px; display: inline-block; }"
            )
            self.msg.show()
            self.lineEdit.clear()
            self.tableWidget.clear()
            self.tableWidget.setRowCount(0)
            self.tableWidget.setColumnCount(0)
            db.close()
            return

        rows, column = getRowsAndColumns(cursor)  # to get columns and Rows of Table
        defineRowsAndColumnsNum(self.tableWidget, rows, column)  # to set rowsnum and columnsnum in tableWidget
        printRowsAndColumnsInTable(self.tableWidget, column, rows)

    def setEmployNameFormat(self):
        rDate = QRegularExpression("[A-Za-zäüöÄÜÖ]*")
        valida = QRegularExpressionValidator(rDate)
        self.lineEdit.setValidator(valida)
        self.lineEdit.setMaxLength(10)
