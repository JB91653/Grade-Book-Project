from PyQt6 import QtCore, QtWidgets
from student_gui import Ui_StudentRecord
from typing import TypedDict

Student_Record = TypedDict(
    'Student_Record', {'student id': int,
    'first name': str,
    'last name': str,
    'birthdate': str,
    'grade level': str,
    'gender': str,
    'notes': str,
    'status': bool,
    'grades': dict[int, int]
                   }
)

class New_Student(QtWidgets.QMainWindow, Ui_StudentRecord):
    """
    This class checks for and populates new grade book student records.
    """
    student_id = 0
    num_students = 0
    student_added = QtCore.pyqtSignal(dict)
    student_modified = QtCore.pyqtSignal(dict)
    student_deleted = QtCore.pyqtSignal(dict)
    student_record_window_closed = QtCore.pyqtSignal()

    def __init__(self, student_dictionary, student_dictionary_max_id: int) -> None:
        super().__init__()
        self.setupUi(self)
        self.setFixedSize(self.size())
        self.student_id = self.student_id
        self.student_status = True
        self.grades = {}
        self.student_id = student_dictionary_max_id
        self.num_students = student_dictionary_max_id

        self.initial_hidden_labels = (self.label_select_initial, self.label_add, self.label_add_2, self.label_add_3, self.label_add_4,
                                      self.label_add_5, self.label_add_6, self.label_modify_1, self.label_modify_2, self.label_modify_3,
                                      self.label_modify_4, self.label_modify_5, self.label_modify_6, self.label_modify_7, self.label_delete_1)

        self.initial_hide()

        self.plainTextEdit_add_student_notes.setTabChangesFocus(True)
        self.plainTextEdit_modify_student_notes.setTabChangesFocus(True)

        self.pushButton_continue_initial.clicked.connect(self.screen_selection)
        self.pushButton_continue_modify_student.clicked.connect(self.continue_modify_student)
        self.pushButton_continue_delete_student.clicked.connect(self.continue_delete_student)

        self.pushButton_back_add_student.clicked.connect(self.back_student)
        self.pushButton_back_modify_student_1.clicked.connect(self.back_student)
        self.pushButton_back_modify_student_2.clicked.connect(lambda checked=False: self.stackedWidget.setCurrentIndex(2) and self.label_modify_1.hide())
        self.pushButton_back_delete_student_1.clicked.connect(self.back_student)
        self.pushButton_back_delete_student_2.clicked.connect(lambda checked=False: self.stackedWidget.setCurrentIndex(4) and self.label_delete_1.hide())

        self.pushButton_cancel_initial.clicked.connect(self.close)
        self.pushButton_cancel_add_student.clicked.connect(self.close)
        self.pushButton_cancel_modify_student_1.clicked.connect(self.close)
        self.pushButton_cancel_modify_student_2.clicked.connect(self.close)
        self.pushButton_cancel_delete_student_1.clicked.connect(self.close)
        self.pushButton_cancel_delete_student_2.clicked.connect(self.close)

        self.pushButton_save_add_student.clicked.connect(self.save_student)
        self.pushButton_save_modify_student.clicked.connect(self.save_modify_student)

        self.pushButton_delete_delete_student.clicked.connect(self.delete_student)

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
        self.student_record_window_closed.emit()
        event.accept()

    def initial_hide(self) -> None:
        """
        This function hides error messages on initial screen.
        """
        for label in self.initial_hidden_labels:
            label.hide()

    def screen_selection(self) -> None:
        """
        This function determines which assignment screen is shown based on user input.
        """
        if self.comboBox_initial.currentIndex() == 0:
            self.label_select_initial.show()

        elif self.comboBox_initial.currentIndex() == 1:
            self.stackedWidget.setCurrentIndex(1)

        elif self.comboBox_initial.currentIndex() == 2:
            self.stackedWidget.setCurrentIndex(2)

        elif self.comboBox_initial.currentIndex() == 3:
            self.stackedWidget.setCurrentIndex(4)

    def save_student(self) -> None:
        """
        This function saves the new student information, based on user inputs, to the database.
        """
        if (
                self.lineEdit_add_student_first_name.text().strip() == "" or self.lineEdit_add_student_last_name.text().strip() == ""
                or self.comboBox_add_student_gender.currentText().strip() == "Gender") or self.comboBox_add_student_grade_level.currentText().strip() == "Grade Level":
            for label in (self.label_add, self.label_add_2, self.label_add_3, self.label_add_4, self.label_add_5,
                          self.label_add_6):
                label.show()
        else:
            self.student_id += 1
            self.num_students += 1
            raw_date = QtCore.QDate(self.dateEdit_add_birthdate.date())
            birthdate = raw_date.toString('yyyy-MM-dd')

            new_student: Student_Record = {
                'student id': int(self.student_id),
                'first name': self.lineEdit_add_student_first_name.text().strip(),
                'last name': self.lineEdit_add_student_last_name.text().strip(),
                'birthdate': birthdate,
                'grade level': self.comboBox_add_student_grade_level.currentText().strip(),
                'gender': self.comboBox_add_student_gender.currentText().strip(),
                'notes': self.plainTextEdit_add_student_notes.toPlainText().strip(),
                'status': self.student_status,
                'grades': self.grades.copy()
            }

            for item in (self.lineEdit_add_student_first_name, self.lineEdit_add_student_last_name):
                item.clear()
            self.comboBox_add_student_grade_level.setCurrentText("Grade Level")
            self.comboBox_add_student_gender.setCurrentText("Gender")
            self.dateEdit_add_birthdate.setDate(QtCore.QDate(2000, 1, 1))
            self.plainTextEdit_add_student_notes.setPlainText("")
            self.lineEdit_add_student_first_name.setFocus()

            self.student_added.emit(new_student)

    def save_modify_student(self) -> None:
        """
        This function updates the user modified student information, based on user inputs, in the database.
        """
        for label in (self.label_modify_1, self.label_modify_2, self.label_modify_3, self.label_modify_4,
                      self.label_modify_5, self.label_modify_6, self.label_modify_7):
            label.show()
            raw_date = QtCore.QDate(self.dateEdit_modify_birthdate.date())
            birthdate = raw_date.toString('yyyy-MM-dd')

        modified_student: Student_Record = {
            'student id': int(self.student_id),
            'first name': self.lineEdit_modify_student_first_name.text().strip(),
            'last name': self.lineEdit_modify_student_last_name.text().strip(),
            'birthdate': birthdate,
            'grade level': self.comboBox_modify_student_grade_level.currentText().strip(),
            'gender': self.comboBox_modify_student_gender.currentText().strip(),
            'notes': self.plainTextEdit_modify_student_notes.toPlainText().strip(),
            'status': self.student_status,
            'grades': self.grades
        }

        for item in (self.lineEdit_modify_student_first_name, self.lineEdit_modify_student_last_name):
            item.clear()

        self.comboBox_modify_student_grade_level.setCurrentText("Grade Level")
        self.comboBox_modify_student_gender.setCurrentText("Gender")
        self.dateEdit_modify_birthdate.setDate(QtCore.QDate(2000, 1, 1))
        self.plainTextEdit_modify_student_notes.setPlainText("")
        self.lineEdit_modify_student_first_name.setFocus()

        self.student_modified.emit(modified_student)

    def continue_modify_student(self, student_dictionary: dict[int, Student_Record]) -> None:
        """
        This function opens the student modification screen and populates it with the existing student database.
        :param student_dictionary: Student record database.
        """
        student_dictionary = student_dictionary
        student_id_list = list(student_dictionary)
        comboBox_list = []

        for student in (student_dictionary):
            comboBox_list.append(student_dictionary[f"{student['student id']} - {student['first name']} {student['last name']}"])
        print(comboBox_list)

        # for student_id in student_id_list:
        #     self.comboBox_modify.addItem(student_id)
        item_num = 1
        items_to_add = len(comboBox_list)
        for item in range(items_to_add):
            self.comboBox_modify.addItem("")
        for item in range(items_to_add):
            for student in comboBox_list:
                self.comboBox_modify.setItemText(item_num, student)
                item_num += 1


        if self.comboBox_modify.currentIndex() == 0:
            self.label_modify_1.show()
        else:
            self.stackedWidget.setCurrentIndex(3)

    def continue_delete_student(self) -> None:
        """
        This function opens the student delete screen and populates it with the existing student database.
        """
        if self.comboBox_delete.currentIndex() == 0:
            self.label_delete_1.show()
        else:
            self.stackedWidget.setCurrentIndex(5)
            self.label_delete_3.setText("")
            self.label_delete_4.setText("")

    def delete_student(self, student_dictionary) -> None:
        """
        This function populates the student database for record selection and marks the selected student as inactive.
        :param student_dictionary: Student record database.
        """
        student_dictionary = student_dictionary.copy()
        comboBox_list = []
        for student in (student_dictionary):
            comboBox_list.append(
                student_dictionary[f"{student['student id']} - {student['first name']} {student['last name']}"])

        for student in (comboBox_list):
            self.comboBox_delete.addItem(student)

    def back_student(self) -> None:
        """
        This function returns to the main screen in the student user interface.
        """
        self.stackedWidget.setCurrentIndex(0)
        self.initial_hide()