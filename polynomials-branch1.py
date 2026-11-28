print("678")


coefficient1 = [2, 3, 4, 5]
#print(coefficient1)
coefficient2 = [5, 6, 7]
#print(coefficient2)
coefficient3 = [1, 2]
coefficient4 = [0, 2]
coefficient5 = [0]


class Polynomial:
    
    def __init__(self, coefficient):
        self.coefficient = coefficient
        self.terms = []
        
        for i in range(len(coefficient)):
            power = i 
            self.terms.append((coefficient[i], power))
        
        
        
    def print_polynomial(self):
        for coefficient, power in self.terms:
            print(coefficient,"x^",power, " + ")
        print()
            
    
    def eval(self, x):
        result = 0
        for coefficient, power in self.terms:
            result += coefficient * x ** power
        print(result)
            
            
            
   # def add_polynomial(self, secondary):
    #    result = []

     #   for i in range(len(self.coefficient)):
      #      result.append(self.coefficient[i] + secondary.coefficient[i])

       # return Polynomial(result)
    
    
    def add_polynomial(self, secondary):
        result = []

        for i in range(max(len(self.coefficient), len(secondary.coefficient))):

            if i < len(self.coefficient):
                num1 = self.coefficient[i]
            else:
                num1 = 0

            if i < len(secondary.coefficient):
                num2 = secondary.coefficient[i]
            else:
                num2 = 0

            result.append(num1 + num2)

        return Polynomial(result)
    
    
    
    def multiply_polynomial(self, secondary):
        result = [0] * (len(self.coefficient) + len(secondary.coefficient))

        for i in range(len(self.coefficient)):
            for j in range(len(secondary.coefficient)):
                num1 = self.coefficient[i]
                num2 = secondary.coefficient[j]

                multiplied = num1 * num2
                power = i + j

                result[power] = result[power] + multiplied

        return Polynomial(result)


polynomial1 = Polynomial(coefficient1)
polynomial2 = Polynomial(coefficient2)
polynomial3 = Polynomial(coefficient3)
polynomial4 = Polynomial(coefficient4)
polynomial5 = Polynomial(coefficient5)
print("--polynomial 1---------------------")
polynomial1.print_polynomial() 
print("--polynomial 2---------------------")
polynomial2.print_polynomial()
print("--polynomial 1 evaluation ---------------------")

polynomial1.eval(2)
print("--polynomial 2 evaluation---------------------")
polynomial2.eval(2)
print("--polynomial 1 + polynomial 2---------------------")
added_polynomial = polynomial1.add_polynomial(polynomial2)
added_polynomial.print_polynomial()
print("--polynomial 1 + polynomial 2 evaluation---------------------")
added_polynomial.eval(2)
print("--polynomial 1 times polynomial 2---------------------")
multiplied_polynomial = polynomial1.multiply_polynomial(polynomial2)
multiplied_polynomial.print_polynomial()
print("--polynomial 1 times polynomial 2 evaluation---------------------")
multiplied_polynomial.eval(2)
print("----test case 1---------------")
polynomial3.print_polynomial()
polynomial4.print_polynomial()
multiplied_polynomial2 = polynomial3.multiply_polynomial(polynomial4)
multiplied_polynomial2.print_polynomial()
print("-----test case 2 (corner case)-------------------")
polynomial5.print_polynomial()
polynomial5.eval(1)
print("print-----")
polynomial3.print_polynomial()
polynomial5.print_polynomial()
print("multiplication and evaluation-----")
multiplied_polynomial3 = polynomial4.multiply_polynomial(polynomial5)
multiplied_polynomial3.print_polynomial()
multiplied_polynomial3.eval(200)




