class Calculator:
    """Простой калькулятор с основными арифметическими операциями."""

    def add(self, a, b):
        """Возвращает сумму a и b."""
        return a + b

    def subtract(self, a, b):
        """Возвращает разность a и b."""
        return a - b

    def multiply(self, a, b):
        """Возвращает произведение a и b."""
        return a * b

    def divide(self, a, b):
        """Делит a на b; при b == 0 бросает ValueError."""
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b

    def power(self, a, b):
        """Возводит a в степень b."""
        return a ** b
