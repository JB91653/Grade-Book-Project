from PyQt6 import QtCore, QtWidgets
from assignments_gui import Ui_Assignments
from typing import TypedDict

Assignment_Record = TypedDict(
    'Assignment_Record', {
        'assignment id': int,
        'assignment name': str,
        'points possible': int,
        'due date': str,
        'assignment status': bool,
        'notes': str,
    }
)

class Create_Assignments(QtWidgets.QMainWindow, Ui_Assignments):
    """
    This class checks for and populates new grade book assignments.
    """
    assignment_id = 0
    num_assignments = 0
    assignment_added = QtCore.pyqtSignal(dict)
    assignment_modified = QtCore.pyqtSignal(dict)
    assignment_deleted = QtCore.pyqtSignal(dict)
    assignment_record_window_closed = QtCore.pyqtSignal()

    def __init__(self, assignment_dictionary, assignment_dictionary_max_id) -> None:
        super().__init__()
        self.setupUi(self)
        self.setFixedSize(self.size())
        self.assignment_id = self.assignment_id
        self.assignment_status = True
        self.assignment_id = assignment_dictionary_max_id
        self.num_assignments = assignment_dictionary_max_id


        self.initial_hidden_labels = (self.label_select_initial, self.label_add, self.label_modify, self.label_modify_2, self.label_delete)

        self.initial_hide()

        self.plainTextEdit_add_assignment_notes.setTabChangesFocus(True)
        self.plainTextEdit_modify_assignment_notes.setTabChangesFocus(True)

        self.button_continue_initial.clicked.connect(self.screen_selection)
        self.button_continue_modify.clicked.connect(self.continue_modify_assignment)
        self.button_continue_delete.clicked.connect(self.continue_delete_assignment)

        self.button_back_add.clicked.connect(self.back_assignment)
        self.button_back_modify.clicked.connect(self.back_assignment)
        self.button_back_modify_2.clicked.connect(lambda checked=False: self.stackedWidget.setCurrentIndex(2) and self.label_modify.hide())
        self.button_back_delete.clicked.connect(self.back_assignment)
        self.button_back_delete_2.clicked.connect(lambda checked=False: self.stackedWidget.setCurrentIndex(4) and self.label_delete.hide())

        self.button_cancel_initial.clicked.connect(self.close)
        self.button_cancel_add.clicked.connect(self.close)
        self.button_cancel_modify.clicked.connect(self.close)
        self.button_cancel_modify_2.clicked.connect(self.close)
        self.button_cancel_delete.clicked.connect(self.close)
        self.button_cancel_delete_2.clicked.connect(self.close)

        self.button_save_add.clicked.connect(self.save_new_assignment)
        self.button_save_modify.clicked.connect(self.modify_assignment)

        self.button_delete.clicked.connect(self.delete_assignment)

    # Close window by pressing 'esc'
    def keyPressEvent(self, event) -> None:
        """
        This function checks for an 'esc' press and closes the user interface when sensed.
        :param event: 'Esc' press by user
        """
        if event.key() == QtCore.Qt.Key.Key_Escape:
            self.close()

    # Sends signal to write assignment data to file when assignment record window closes
    def closeEvent(self, event) -> None:
        """
        This function checks for the user interface to close and sends a signal to the main program to update the window open tracking variable.
        :param event: Window closed for any reason.
        """
        self.assignment_record_window_closed.emit()
        event.accept()

    # Hides error message labels for initial window setup.
    def initial_hide(self) -> None:
        """
        This function hides error messages on initial screen.
        """
        for label in self.initial_hidden_labels:
            label.hide()

    # Opens the requested screen for user input.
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

    # Reads user inputs and creates new assignment.
    def save_new_assignment(self) -> None:
        """
        This function saves the new assignment information to the database.
        """
        if self.lineEdit_add_assignment_name.text().strip() == "" or self.dateEdit_add_due_date.date() == "" or self.lineEdit_add_points_possible.text().strip() == "":
            self.label_add.show()
        else:
            self.assignment_id += 1
            self.num_assignments += 1
            raw_date = QtCore.QDate(self.dateEdit_add_due_date.date())
            due_date = raw_date.toString('yyyy-MM-dd')

            new_assignment: Assignment_Record = {
                'assignment id': int(self.assignment_id),
                'assignment name': self.lineEdit_add_assignment_name.text().strip(),
                'points possible': self.lineEdit_add_points_possible.text().strip(),
                'due date': due_date,
                'assignment status': True,
                'notes': self.plainTextEdit_add_assignment_notes.toPlainText().strip()
            }

            for line in (self.lineEdit_add_assignment_name, self.lineEdit_add_points_possible):
                line.clear()
            self.dateEdit_add_due_date.setDate(QtCore.QDate(2000, 1, 1))
            self.plainTextEdit_add_assignment_notes.setPlainText("")
            self.lineEdit_add_assignment_name.setFocus()

            self.assignment_added.emit(new_assignment)

    def continue_modify_assignment(self, assignment_dictionary: dict[int, Assignment_Record]) -> None:
        """
        This function opens the assignment modification screen and populates it with the existing assignment database.
        :param assignment_dictionary: Student record database.
        """
        assignment_dictionary = assignment_dictionary
        if self.comboBox_modify.currentIndex() == 0:
            self.label_modify.show()
        else:
            self.stackedWidget.setCurrentIndex(3)

    def modify_assignment(self) -> None:
        if self.lineEdit_modify_assignment_name.text() == "" or self.dateEdit_modify_due_date.date() == "" or self.lineEdit_modify_points_possible.text() == "":
            self.label_modify.show()
        else:
            raw_date = QtCore.QDate(self.dateEdit_modify_due_date.date())
            due_date = raw_date.toString('yyyy-MM-dd')
            modified_assignment: Assignment_Record = {
                'assignment id': int(self.assignment_id),
                'assignment name': self.lineEdit_modify_assignment_name.text().strip(),
                'points possible': self.lineEdit_modify_points_possible.text().strip(),
                'due date': due_date,
                'assignment status': True,
                'notes': self.plainTextEdit_modify_assignment_notes.toPlainText().strip()
            }

            for line in (self.lineEdit_modify_assignment_name, self.lineEdit_modify_points_possible):
                line.clear()
            self.dateEdit_modify_due_date.setDate(QtCore.QDate(2000, 1, 1))
            self.plainTextEdit_modify_assignment_notes.setPlainText("")
            self.lineEdit_modify_assignment_name.setFocus()

            self.assignment_added.emit(modified_assignment)

    def continue_delete_assignment(self) -> None:
        """
        This function opens the assignment delete screen and populates it with the existing assignment database.
        """
        if self.comboBox_delete.currentIndex() == 0:
            self.label_delete.show()
        else:
            self.stackedWidget.setCurrentIndex(5)
            self.label_delete_3.setText("")
            self.label_delete_4.setText("")

    def delete_assignment(self, assignment_dictionary: dict[int, AssertionError]) -> None:
        """
        This function populates the assignment database for record selection and marks the selected assignment as inactive.
        :param assignment_dictionary: Student record database.
        """
        pass

    def back_assignment(self) -> None:
        """
        This function returns to the main screen in the assignment user interface.
        """
        self.stackedWidget.setCurrentIndex(0)
        self.initial_hide()
