from abc import ABC, abstractmethod
# 父类
class Calculator(ABC):
    @abstractmethod
    def calculate(self,a,b):
        pass
# 加法类
class AddCalculator(Calculator):
    def calculate(self,a,b):

        return a+b
# 减法类
class SubCalculator(Calculator):
    def calculate(self,a,b):

        return a-b
# 乘法类
class MulCalculator(Calculator):


    def calculate(self,a,b):

        return a*b
# 除法类
class DivCalculator(Calculator):
    def calculate(self,a,b):

        if b==0:

            return "除数不能为0"

        return a/b