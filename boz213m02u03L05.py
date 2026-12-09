#boz213m02u03L05 Bir Düzlem Üzerindeki Noktalar
import math


class Point:
    def __init__(self, x=0.0, y=0.0):
        # Koordinatları özel (private) ve ondalıklı sayı (float) olarak saklıyoruz
        self.__x = float(x)
        self.__y = float(y)

    def getx(self):
        # Özel __x değerini dışarıya döndürür
        return self.__x

    def gety(self):
        # Özel __y değerini dışarıya döndürür
        return self.__y

    def distance_from_xy(self, x, y):
        # Mevcut nokta ile verilen (x, y) koordinatları arasındaki hipotenüsü hesaplar
        return math.hypot(self.__x - x, self.__y - y)

    def distance_from_point(self, point):
        # Mevcut nokta ile başka bir Point nesnesi arasındaki mesafeyi hesaplar
        return self.distance_from_xy(point.getx(), point.gety())


point1 = Point(0, 0)
point2 = Point(1, 1)
print(point1.distance_from_point(point2))
print(point2.distance_from_xy(2, 0))
