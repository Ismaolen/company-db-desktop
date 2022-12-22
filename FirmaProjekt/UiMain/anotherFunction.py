from PyQt6 import QtCore, QtGui, QtWidgets
import MySQLdb as mdb
from PyQt6.QtWidgets import QHeaderView


def returnToMain(self, wichWindow, HauptMainWindow):
    self.sub_window = QtWidgets.QMainWindow()
    self.ui = wichWindow
    self.ui.setupUi(self.sub_window)
    HauptMainWindow.centralWidget().setVisible(False)
    HauptMainWindow.setCentralWidget(self.sub_window)
    self.sub_window.show()


def setTableStayle(tableWidget):
    tableWidget.setStyleSheet("font:  35pt \"Cantarell\";\n"
                              "color:rgb(0, 0, 0);\n"
                              "background-color: rgb(255, 255, 255);")
    # to set columwidth group by Text size
    tableWidget.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.ResizeToContents)


def connectToDataBase():
    DBNAME = "firma"
    DBHOST = "localhost"
    DBUSER = "<DB_USER>"
    DBPASS = "<DB_PASSWORD>"
    db = mdb.connect(DBHOST, DBUSER, DBPASS, DBNAME)
    return db


def getRowsAndColumns(cursor):
    rows = cursor.fetchall()  # to add the result form sql command to cursor and save it in rows
    column = [i[0] for i in cursor.description]  # extract the first line(columnams) from rows
    return rows, column


def defineRowsAndColumnsNum(tableWidget, rows, column):
    tableWidget.setRowCount(len(rows))  # Zeilenanzahl bestimmen
    tableWidget.setColumnCount(len(column))  # spalten Anzahl bestimmen
    tableWidget.setHorizontalHeaderLabels(column)  # set spalten Namen


def printRowsAndColumnsInTable(tableWidget, column, rows):
    for columnNum in range(len(column)):
        for rowNum in range(len(rows)):
            tableWidget.setItem(rowNum, columnNum, QtWidgets.QTableWidgetItem(str(rows[rowNum][columnNum])))
            '''
            if str(rows[rowNum][columnNum]).isdecimal():
                item = QtWidgets.QTableWidgetItem(str(rows[rowNum][columnNum]))
                item.setTextAlignment(Qt.AlignmentFlag.AlignRight)
                tableWidget.setItem(rowNum, columnNum, item)
            '''


def printTableInTableWidget(tableWidget, sqlCommand="SELECT User, Host, plugin FROM mysql.user;"):
    db = connectToDataBase()
    cursor = db.cursor()
    print("Connected")  # to do later for break the funktion if error habens with the connection
    setTableStayle(tableWidget)
    cursor.execute(sqlCommand)  # to do the sql command
    rows, column = getRowsAndColumns(cursor)  # to get columns and Rows of Table
    defineRowsAndColumnsNum(tableWidget, rows, column)  # to set rowsnum and columnsnum in tableWidget
    printRowsAndColumnsInTable(tableWidget, column, rows)
