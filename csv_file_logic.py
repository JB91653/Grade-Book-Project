import csv
from PyQt6 import QtCore, QtWidgets
from new_csv_gui import Ui_New_CSV
from open_csv_gui import Ui_Open_CSV

class New_CSV(QtWidgets.QMainWindow, Ui_New_CSV):
    """
    This class checks for existing files and creates new grade book CSV files if they don't exist..
    """
    new_file_window_closed = QtCore.pyqtSignal()
    window_title = QtCore.pyqtSignal(str)
    student_csv_file_name = QtCore.pyqtSignal(str)
    assignment_csv_file_name = QtCore.pyqtSignal(str)

    def __init__ (self) -> None:
        super().__init__()
        self.setupUi(self)
        self.setFixedSize(self.size())

        self.label_new_file.hide()

        self.pushButton_new_file_save.clicked.connect(self.new_student_csv_file)
        self.pushButton_new_file_cancel.clicked.connect(self.close)


    def new_student_csv_file(self) -> None:
        """
        This function creates new csv files for student and assignment records.
        """
        file_name = self.lineEdit_new_file.text().strip()
        window_title = file_name + " Grade Book"
        student_csv_file_name = file_name + " Grade Book - Students"
        assignment_csv_file_name = file_name + " Grade Book - Assignments"

        try:
            # Verify no invalid characters are in file name.
            for letter in "/\<>|?#*:":
                    if letter in file_name:
                        raise IOError()

            # Verify file name is not blank.
            if file_name == "":
                raise ValueError()

            else:
                # Creates student csv file if it doesn't already exist.
                with open(student_csv_file_name, 'x', newline='') as csvfile:
                    self.close()
                    write_file = csv.writer(csvfile)
                    write_file.writerow([student_csv_file_name])
                    write_file.writerow(['student id', 'first name', 'last name', 'birth date', 'grade level',
                     'gender', 'notes', 'status', 'grades'])
                    self.student_csv_file_name.emit(student_csv_file_name)
                    self.window_title.emit(window_title)

                # Creates assignment csv file if it doesn't already exist.
                with open(assignment_csv_file_name, 'x', newline='') as csvfile:
                    self.close()
                    write_file = csv.writer(csvfile)
                    write_file.writerow([assignment_csv_file_name])
                    write_file.writerow(['assignment id', 'assignment name', 'points possible', 'due date',
                     'assignment status', 'notes'])
                    self.assignment_csv_file_name.emit(assignment_csv_file_name)

        # FileExistsError displays 'File already exists' message if file is already in directory.
        except FileExistsError:
            self.lineEdit_new_file.clear()
            self.label_new_file.setText("File already exists")
            self.label_new_file.setGeometry(QtCore.QRect(135,60,165,20))
            self.label_new_file.show()
            self.lineEdit_new_file.setFocus()

        # IOError displays 'Enter valid file name' message if file name is invalid or contains invalid characters.
        except IOError:
            self.lineEdit_new_file.clear()
            self.label_new_file.setText("Enter valid file name")
            self.label_new_file.setGeometry(QtCore.QRect(135,60,165,20))
            self.label_new_file.show()
            self.lineEdit_new_file.setFocus()

        # ValueError displays 'File name cannot be empty' message if no file name is entered.
        except ValueError:
            self.label_new_file.setText("File name cannot be empty")
            self.label_new_file.setGeometry(QtCore.QRect(113,60,165,20))
            self.label_new_file.show()
            self.lineEdit_new_file.setFocus()

    def keyPressEvent(self, event):
        """
        This function checks for an 'esc' press and closes the user interface when sensed.
        :param event: 'Esc' press by user
        """
        if event.key() == QtCore.Qt.Key.Key_Escape:
            self.close()

    def closeEvent(self, event) -> None:
        """
        This function checks for the user interface to close and sends a signal to the main program to update the window open tracking variable.
        :param event: Window closed for any reason.
        """
        self.new_file_window_closed.emit()
        event.accept()

class Open_CSV(QtWidgets.QMainWindow, Ui_Open_CSV):
    """
    This class checks for and opens existing grade book csv files.
    """
    open_file_window_closed = QtCore.pyqtSignal()
    student_csv_file_name = QtCore.pyqtSignal(str)
    assignment_csv_file_name = QtCore.pyqtSignal(str)
    window_title = QtCore.pyqtSignal(str)

    def __init__ (self) -> None:
        super().__init__()
        self.setupUi(self)
        self.setFixedSize(self.size())

        self.label_open_file.hide()

        self.pushButton_open_file_open.clicked.connect(self.open_student_csv_file)
        self.pushButton_open_file_cancel.clicked.connect(self.close)

    def open_student_csv_file(self) -> None:
        """
        This function checks for a valid user input and opens the requested CSV files to populate the grade book.
        """
        file_name = self.lineEdit_open_file.text().strip()
        window_title = file_name + " Grade Book"
        student_csv_file_name = file_name + " Grade Book - Students"
        assignment_csv_file_name = file_name + " Grade Book - Assignments"

        try:
            # Verify no invalid characters are in file name
            for letter in "/\<>|?#*:":
                    if letter in file_name:
                        raise IOError()

            # Verify file name is not blank
            if file_name == "":
                raise ValueError()

            else:
                with open(student_csv_file_name, 'r', newline='') as csvfile:
                    self.student_csv_file_name.emit(student_csv_file_name)
                    self.assignment_csv_file_name.emit(assignment_csv_file_name)
                    self.window_title.emit(window_title)
                    self.close()

        # FileNotFoundError displays 'File does not exist' if user enters a file name that is not found in the directory.
        except FileNotFoundError:
            self.lineEdit_open_file.clear()
            self.label_open_file.setText("File does not exist")
            self.label_open_file.setGeometry(QtCore.QRect(135,60,165,20))
            self.label_open_file.show()
            self.lineEdit_open_file.setFocus()

        # IOError displays 'Enter valid file name' message if file name is invalid or contains invalid characters.
        except IOError:
            self.lineEdit_open_file.clear()
            self.label_open_file.setText("Enter valid file name")
            self.label_open_file.setGeometry(QtCore.QRect(135,60,165,20))
            self.label_open_file.show()
            self.lineEdit_open_file.setFocus()

        # ValueError displays 'File name cannot be empty' message if no file name is entered.
        except ValueError:
            self.label_open_file.setText("File name cannot be empty")
            self.label_open_file.setGeometry(QtCore.QRect(113,60,165,20))
            self.label_open_file.show()
            self.lineEdit_open_file.setFocus()
        if file_name == "":
            self.label_open_file.show()

    # Close window by pressing 'esc'
    def keyPressEvent(self, event) -> None:
        """
        This function checks for an 'esc' press and closes the user interface when sensed.
        :param event: 'Esc' press by user
        """
        if event.key() == QtCore.Qt.Key.Key_Escape:
            self.close()

    def closeEvent(self, event) -> None:
        """
        This function checks for the user interface to close and sends a signal to the main program to update the window open tracking variable.
        :param event: Window closed for any reason.
        """
        self.open_file_window_closed.emit()
        event.accept()
