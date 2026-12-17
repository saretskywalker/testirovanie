a=float(input('введите сторону a: '))
b=float(input('введите сторону b: '))
c=float(input('введите сторону c: '))

if a<=0 or b<=0 or c<=0 or a+b<=c or a+c<=b or b+c<=a:
    print('треугольник не существует')
elif a==b==c:
    print('треугольник равносторонний')
elif a==b or a==c or b==c:
    print('треугольник равнобедренный')
else:
    print('треугольник разносторонний')