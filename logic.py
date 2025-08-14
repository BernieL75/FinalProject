from PyQt6.QtWidgets import *
from menu import *

class Logic(QMainWindow, Ui_MainWindow):
    """
    Main application logic for the meal ordering GUI.

    Handles user interactions across appetizer, meal and dessert sections,
    updates subtotals dynamically, and calculates the final total.
    """
    def __init__(self) -> None:
        """
        Connects all the widgets used in the GUI.
        """
        super().__init__()
        self.setupUi(self)

        self.frame_Meals.hide()
        self.frame_Desserts.hide()

        self.buttonGroup_Appetizers.buttonToggled.connect(lambda btn, checked: self.appetizers())
        self.pushButton_AppNext.setEnabled(False)
        self.pushButton_AppNext.clicked.connect(self.appetizers_next)
        self.buttonGroup_Meals.buttonToggled.connect(lambda btn, checked: self.meals())
        self.pushButton_MealNext.setEnabled(False)
        self.pushButton_MealNext.clicked.connect(self.meals_next)
        self.radioButton_NoDessert.clicked.connect(self.desserts)
        self.buttonGroup_Desserts.buttonToggled.connect(lambda btn, checked: self.desserts())
        self.radioButton_NoMeal.toggled.connect(self.meals)
        self.radioButton_Burger.toggled.connect(self.meals)
        self.radioButton_Chicken.toggled.connect(self.meals)
        self.checkBox_Cheese.stateChanged.connect(self.meals)
        self.lineEdit_MealQuantity.textChanged.connect(self.meals)
        self.radioButton_Cookies.toggled.connect(self.desserts)
        self.radioButton_Cheesecake.toggled.connect(self.desserts)
        self.radioButton_ChocolateCake.toggled.connect(self.desserts)
        self.lineEdit_DessertQuantity.textChanged.connect(self.desserts)
        self.pushButton_Complete.setEnabled(False)
        self.pushButton_Complete.clicked.connect(self.submit)

    def appetizers(self) -> float:
        """
        Calculates the subtotal for appetizers based on the selected options.

        Reads:
        - appetizer type from selected radio button

        Updates:
        - self.label_Subtotal1 with the formatted subtotal
        - Enables self.pushButton_AppNext if a valid appetizer is selected

        Returns:
            float: Subtotal for the selected appetizer.
        """
        if self.radioButton_NoAppetizer.isChecked():
            subtotal1 = 0.00
        elif self.radioButton_Chips.isChecked():
            subtotal1 = 3.50
        elif self.radioButton_Motz.isChecked():
            subtotal1 = 4.50
        elif self.radioButton_Pretzels.isChecked():
            subtotal1 = 5.50
        else:
            subtotal1 = None

        if subtotal1 is not None:
            self.label_Subtotal1.setText(f'${subtotal1:.2f}')
            self.pushButton_AppNext.setEnabled(True)

        return subtotal1

    def appetizers_next(self) -> None:
        """
        Enables the meal section of the ordering.
        """
        self.frame_Meals.show()
        self.meals()

    def meals(self) -> float:
        """
        Calculates the subtotal for meals based on selected options and quantity.

        Reads:
        - Meal type from selected radio button
        - Quantity from lineEdit_MealQuantity
        - Cheese preference from checkbox_Cheese

        Updates:
        - self.label_Subtotal2 with the formatted subtotal
        - Enables or disables self.lineEdit_MealQuantity and self.pushButton_MealQuantityEnter
        - Enables or disables self.checkBox_Cheese
        - Enables self.pushButton_MealNext if a valid meal is selected

        Returns:
             float: Subtotal for the selected meal options
        """
        try:
            meal_quantity = float(self.lineEdit_MealQuantity.text())
            if meal_quantity < 1:
                meal_quantity = 1
        except ValueError:
            meal_quantity = 1

        if self.radioButton_NoMeal.isChecked():
            self.checkBox_Cheese.setEnabled(False)
            self.checkBox_Cheese.setChecked(False)
            self.lineEdit_MealQuantity.setEnabled(False)
            self.lineEdit_MealQuantity.setText("0")
            self.pushButton_MealQuantityEnter.setEnabled(False)
            subtotal2 = 0.00
        elif self.radioButton_Burger.isChecked():
            self.lineEdit_MealQuantity.setEnabled(True)
            self.pushButton_MealQuantityEnter.setEnabled(True)
            self.checkBox_Cheese.setEnabled(True)
            subtotal2 = 5.50 * meal_quantity
        elif self.radioButton_Chicken.isChecked():
            self.lineEdit_MealQuantity.setEnabled(True)
            self.pushButton_MealQuantityEnter.setEnabled(True)
            self.checkBox_Cheese.setEnabled(True)
            subtotal2 = 6.50 * meal_quantity
        elif self.radioButton_Spaghetti.isChecked():
            self.lineEdit_MealQuantity.setEnabled(True)
            self.pushButton_MealQuantityEnter.setEnabled(True)
            self.checkBox_Cheese.setEnabled(True)
            subtotal2 = 8.50 * meal_quantity
        else:
            subtotal2 = None

        if self.checkBox_Cheese.isChecked() and subtotal2 is not None:
            subtotal2 += 1.25 * meal_quantity

        if subtotal2 is not None:
            self.label_Subtotal2.setText(f'${subtotal2:.2f}')
            self.pushButton_MealNext.setEnabled(True)
        return subtotal2

    def meals_next(self) -> None:
        """
        Enables the customer to move onto the dessert section
        """
        self.frame_Desserts.show()
        self.desserts()

    def desserts(self) -> float:
        """
        Calculates the subtotal for desserts based on selected options and quantity.

        Reads:
        - Dessert type from the selected radio button
        - Quantity from lineEdit_DessertQuantity

        Updates:
        - self.label_Subtotal3 with the formatted subtotal
        - Enables or disables self.lineEditDessertQuantity and self.pushButton_DessertQuantity

        Returns:
            float: Subtotal for the selected dessert options
        """
        try:
            dessert_quantity = float(self.lineEdit_DessertQuantity.text())
            if dessert_quantity < 1:
                dessert_quantity = 1
        except ValueError:
            dessert_quantity = 1

        if self.radioButton_NoDessert.isChecked():
            self.lineEdit_DessertQuantity.setEnabled(False)
            self.lineEdit_DessertQuantity.setText("0")
            self.pushButton_DessertQuantityEnter.setEnabled(False)
            subtotal3 = 0.00
        elif self.radioButton_Cookies.isChecked():
            self.lineEdit_DessertQuantity.setEnabled(True)
            self.pushButton_DessertQuantityEnter.setEnabled(True)
            subtotal3 = 2.75 * dessert_quantity
        elif self.radioButton_Cheesecake.isChecked():
            self.lineEdit_DessertQuantity.setEnabled(True)
            self.pushButton_DessertQuantityEnter.setEnabled(True)
            subtotal3 = 6.25 * dessert_quantity
        elif self.radioButton_ChocolateCake.isChecked():
            self.lineEdit_DessertQuantity.setEnabled(True)
            self.pushButton_DessertQuantityEnter.setEnabled(True)
            subtotal3 = 7.25 * dessert_quantity
        else:
            subtotal3 = None

        if subtotal3 is not None:
            self.label_Subtotal3.setText(f'${subtotal3:.2f}')
            self.pushButton_Complete.setEnabled(True)

        return subtotal3

    def submit(self) -> None:
        """
        Calculates the final total for the customer's meal by summing all sections.

        Reads:
        - Appetizer subtotal from 'self.appetizers()'
        - Meal subtotal from 'self.meals()
        - Dessert subtotal from 'self.desserts()'

        Updates:
        - 'self.label_MealTotal' with the formatted total

        Returns:
            float: The final total of the meal
        """
        subtotal1 = self.appetizers()
        subtotal2 = self.meals()
        subtotal3 = self.desserts()
        total = subtotal1 + subtotal2 + subtotal3
        self.label_MealTotal.setText(f'${total:.2f}')
