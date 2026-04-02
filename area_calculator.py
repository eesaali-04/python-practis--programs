def rectangle(a,b):
    area = a * b
    peri = 2 * (a + b)
    print(f'area of the rectangle is {area}')
    print(f'perimeter of the rectangle is {peri}')

rectangle(20,35)

def square(a):
    area = a * a 
    peri = 4 * a
    print(f'Area of the square is {area}')
    print(f'Perimeter of the square is {peri}')

square(20)

def circle(r):
    area = 3.142 * r * r
    peri = 2 * 3.142 * r
    print(f'Area of the circle is {area}')
    print(f'Perimeter of the cirle is {peri}')

circle(5)
