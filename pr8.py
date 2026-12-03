import numpy as np


class DataAnalytics:

    def __init__(self):
        self.__arr = None

    @staticmethod
    def show_title():
        print("========== NUMPY ANALYZER ==========")

    @classmethod
    def create_analyzer(cls):
        return cls()

    def check_array(self):
        if self.__arr is None:
            print("Please create an array first!")
            return False
        return True

    # 1. Array Creation
    def create_array(self):
        print("\n1. 1D Array")
        print("2. 2D Array")
        print("3. 3D Array")

        choice = int(input("Enter choice: "))

        if choice == 1:
            n = int(input("Enter number of elements: "))
            values = list(map(int, input("Enter elements: ").split()))

            if len(values) != n:
                print("Invalid number of elements!")
                return

            self.__arr = np.array(values)

        elif choice == 2:
            r = int(input("Enter rows: "))
            c = int(input("Enter columns: "))

            values = list(map(int, input("Enter elements: ").split()))

            if len(values) != r * c:
                print("Invalid elements!")
                return

            self.__arr = np.array(values).reshape(r, c)

        elif choice == 3:
            l = int(input("Enter layers: "))
            r = int(input("Enter rows: "))
            c = int(input("Enter columns: "))

            values = list(map(int, input("Enter elements: ").split()))

            if len(values) != l * r * c:
                print("Invalid elements!")
                return

            self.__arr = np.array(values).reshape(l, r, c)

        else:
            print("Invalid choice!")
            return

        print("Array Created Successfully!")
        print(self.__arr)
        
    def indexing_slicing(self):
        if not self.check_array():
            return

        print("1. Indexing")
        print("2. Slicing")

        choice = int(input("Enter choice: "))

        if choice == 1:
            index = int(input("Enter index: "))

            try:
                print("Element:", self.__arr.flat[index])
            except IndexError:
                print("Invalid index!")

        elif choice == 2:
            start = int(input("Enter start: "))
            end = int(input("Enter end: "))

            print("Sliced Array:")
            print(self.__arr.flat[start:end])

    # 3. Mathematical Operations
    def mathematical_operations(self):
        if not self.check_array():
            return

        print("\n1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Dot Product")
        print("6. Matrix Multiplication")

        choice = int(input("Enter choice: "))

        if choice in [1, 2, 3, 4]:
            values = list(map(float, input(
                "Enter second array elements: ").split()))

            if len(values) != self.__arr.size:
                print("Array size must be same!")
                return

            arr2 = np.array(values).reshape(self.__arr.shape)

            if choice == 1:
                print("Addition:", self.__arr + arr2)

            elif choice == 2:
                print("Subtraction:", self.__arr - arr2)

            elif choice == 3:
                print("Multiplication:", self.__arr * arr2)

            elif choice == 4:
                if np.any(arr2 == 0):
                    print("Division by zero is not allowed!")
                    return

                print("Division:", self.__arr / arr2)

        elif choice in [5, 6]:

            if self.__arr.ndim != 2:
                print("2D array required!")
                return

            r = int(input("Enter rows: "))
            c = int(input("Enter columns: "))

            values = list(map(float, input(
                "Enter second array elements: ").split()))

            if len(values) != r * c:
                print("Invalid elements!")
                return

            arr2 = np.array(values).reshape(r, c)

            if choice == 5:
                if self.__arr.shape != arr2.shape:
                    print("Both arrays must have same shape!")
                    return

                print("Dot Product:",
                      np.sum(self.__arr * arr2))

            elif choice == 6:
                if self.__arr.shape[1] != arr2.shape[0]:
                    print("Matrix dimensions are incompatible!")
                    return

                print("Matrix Multiplication:")
                print(np.matmul(self.__arr, arr2))

    # 4. Combine and Split
    def combine_split(self):
        if not self.check_array():
            return

        if self.__arr.ndim != 2:
            print("Please create a 2D array first!")
            return

        print("\n1. Combine Arrays")
        print("2. Split Array")

        choice = int(input("Enter choice: "))

        if choice == 1:
            r = int(input("Enter rows: "))
            c = int(input("Enter columns: "))

            values = list(map(int, input(
                "Enter elements: ").split()))

            if len(values) != r * c:
                print("Invalid elements!")
                return

            arr2 = np.array(values).reshape(r, c)

            if c != self.__arr.shape[1]:
                print("Columns must be equal!")
                return

            print("Combined Array:")
            print(np.vstack((self.__arr, arr2)))

        elif choice == 2:
            parts = int(input("Enter number of parts: "))

            if parts <= 0 or self.__arr.shape[0] % parts != 0:
                print("Cannot split equally!")
                return

            result = np.vsplit(self.__arr, parts)

            print("Split Arrays:")
            for arr in result:
                print(arr)

    # 5. Search, Sort and Filter
    def search_sort_filter(self):
        if not self.check_array():
            return

        print("1. Search")
        print("2. Sort")
        print("3. Filter")

        choice = int(input("Enter choice: "))

        if choice == 1:
            value = float(input("Enter value: "))

            result = np.where(self.__arr == value)

            if len(result[0]) > 0:
                print("Value Found:", result)
            else:
                print("Value Not Found!")

        elif choice == 2:
            print("1. Ascending")
            print("2. Descending")

            order = int(input("Enter choice: "))

            arr = np.sort(self.__arr, axis=None)

            if order == 1:
                print("Ascending:", arr)
            elif order == 2:
                print("Descending:", arr[::-1])

        elif choice == 3:
            value = float(input("Enter value: "))

            print("1. Greater Than")
            print("2. Less Than")
            print("3. Equal To")

            condition = int(input("Enter choice: "))

            if condition == 1:
                result = self.__arr[self.__arr > value]

            elif condition == 2:
                result = self.__arr[self.__arr < value]

            elif condition == 3:
                result = self.__arr[self.__arr == value]

            else:
                print("Invalid choice!")
                return

            print("Filtered Array:", result)

    def calculate_statistics(self):
        if not self.check_array():
            return

        print("1. Sum")
        print("2. Mean")
        print("3. Median")
        print("4. Standard Deviation")
        print("5. Variance")
        print("6. Minimum")
        print("7. Maximum")
        print("8. Percentile")
        print("9. Correlation")

        choice = int(input("Enter choice: "))

        arr = self.__arr

        if choice == 1:
            print("Sum:", np.sum(arr))

        elif choice == 2:
            print("Mean:", np.mean(arr))

        elif choice == 3:
            print("Median:", np.median(arr))

        elif choice == 4:
            print("Standard Deviation:", np.std(arr))

        elif choice == 5:
            print("Variance:", np.var(arr))

        elif choice == 6:
            print("Minimum:", np.min(arr))

        elif choice == 7:
            print("Maximum:", np.max(arr))

        elif choice == 8:
            p = float(input("Enter percentile (0-100): "))

            if 0 <= p <= 100:
                print("Percentile:", np.percentile(arr, p))
            else:
                print("Invalid percentile!")

        elif choice == 9:
            values = list(map(float, input(
                "Enter second array elements: ").split()))

            if len(values) != arr.size:
                print("Array sizes must be same!")
                return

            arr2 = np.array(values)

            if np.std(arr) == 0 or np.std(arr2) == 0:
                print("Correlation cannot be calculated!")
                return

            print("Correlation:",
                  np.corrcoef(arr.flatten(), arr2.flatten())[0, 1])


# Main Menu
def main():

    analyzer = DataAnalytics.create_analyzer()

    while True:

        DataAnalytics.show_title()

        print("1. Create NumPy Array")
        print("2. Indexing and Slicing")
        print("3. Mathematical Operations")
        print("4. Combine or Split Arrays")
        print("5. Search, Sort or Filter")
        print("6. Aggregates and Statistics")
        print("7. Exit")

        try:
            choice = int(input("\nEnter your choice: "))

            if choice == 1:
                analyzer.create_array()

            elif choice == 2:
                analyzer.indexing_slicing()

            elif choice == 3:
                analyzer.mathematical_operations()

            elif choice == 4:
                analyzer.combine_split()

            elif choice == 5:
                analyzer.search_sort_filter()

            elif choice == 6:
                analyzer.calculate_statistics()

            elif choice == 7:
                print("Thank you for using NumPy Analyzer!")
                break

            else:
                print("Invalid choice!")

        except ValueError:
            print("Please enter valid input!")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()