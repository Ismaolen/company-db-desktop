# Manage Company

Manage Company is a PyQt6 desktop application for working with a company database. It connects to MariaDB through `MySQLdb` and provides forms for entering records, running queries, and removing entries.

## What it does

- Add employees, departments, department locations, projects, and employee assignments to projects.
- Search for employees by location, look up an employee's birth date and address, and run salary or custom SQL queries. Results appear in tables.
- Remove employees by first name or departments by name.

## Screenshots

| | |
| --- | --- |
| [![Main menu with add, search, and remove options](docs/screenshots/01-main-menu.png)](docs/screenshots/01-main-menu.png)<br>**Main menu** | [![Data entry menu with five record types](docs/screenshots/05-add-records.png)](docs/screenshots/05-add-records.png)<br>**Data entry menu** |
| [![Employee entry form](docs/screenshots/02-add-employee.png)](docs/screenshots/02-add-employee.png)<br>**Add an employee** | [![Form for assigning an employee and hours to a project](docs/screenshots/06-project-assignment.png)](docs/screenshots/06-project-assignment.png)<br>**Assign an employee to a project** |
| [![Location search results for five fictional employees](docs/screenshots/03-employee-search.png)](docs/screenshots/03-employee-search.png)<br>**Find employees by location** | [![Birth date and address for a fictional employee](docs/screenshots/07-employee-details.png)](docs/screenshots/07-employee-details.png)<br>**Look up a birth date and address** |
| [![Salary list with three sample amounts](docs/screenshots/10-salaries.png)](docs/screenshots/10-salaries.png)<br>**List salaries** | [![SQL query returning three fictional department names](docs/screenshots/08-custom-sql.png)](docs/screenshots/08-custom-sql.png)<br>**Run a custom SQL query** |
| [![Employee removal form](docs/screenshots/04-remove-employee.png)](docs/screenshots/04-remove-employee.png)<br>**Remove an employee** | [![Department removal form](docs/screenshots/09-remove-department.png)](docs/screenshots/09-remove-department.png)<br>**Remove a department** |

The screenshots use fictional records.



## Run on Ubuntu

Install and start a local MariaDB server. Make `PyQt6` and `mysqlclient` available to the Python 3.10 interpreter you use to launch the GUI.

```bash
sudo apt install mariadb-server
python3.10 -c 'import PyQt6.QtWidgets, MySQLdb'
```

Create a fresh database named `firma` and a local database user. Grant that user `SELECT`, `INSERT`, `UPDATE`, and `DELETE` on `firma.*`. Match the local username and password to `DBUSER` and `DBPASS` in `connectToDataBase()` in `FirmaProjekt/UiMain/anotherFunction.py`.

From the repository root, import the schema and sample records, then launch the GUI. The import stops before the SQL exercises that delete employee records.

```bash
awk '/^DELETE IGNORE FROM EMPLOYEE / {exit} {print}' FirmaProjekt/Main.sql |
  sudo mariadb --default-character-set=utf8mb4 firma
PYTHONPATH="$PWD" python3.10 -B FirmaProjekt/UserMainWindow.py
```

The import starts by dropping the project tables. Use it only on a disposable database. The monthly salary query encountered a euro-sign decoding error in the tested WSL setup.

## Source layout

```text
FirmaProjekt/
├── UserMainWindow.py   # GUI entry point
├── Main.sql            # Tables, sample records, and monthly salary view
├── UiMain/             # Add, query, and remove menus and database helpers
├── UiFiles/            # Main-window Qt Designer files
├── addDataPyFiles/     # Forms for inserting records
├── addDataUiFiles/     # Qt Designer forms for data entry
├── selectDataPyFiles/  # Query screens
├── selectDataUiFiles/  # Qt Designer forms for queries
├── removeDataPyFiles/  # Record removal screens
├── removeDataUiFiles/  # Qt Designer forms for record removal
└── images/             # GUI background and image path helper
```
