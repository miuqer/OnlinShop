class Product:
    def __init__(self,name,price):
        self._name=name
        self._price=price
    @property
    def name (self):
        return self._name
    @property
    def price (self):
        return self._price
class PhysicalProduct(Product):
    def __init__(self, name, price,weight):
        super().__init__(name, price)
        self._weight=weight
    @property
    def weight(self):
        return self._weight
class DigitalProduct(Product):
    def __init__(self, name, price,download_link):
        super().__init__(name, price)
        self._download_link=download_link
    @property
    def download_link(self):
        return self._download_link
class Cart:
    def __init__ (self):
        self._item=[]
    @property
    def item(self):
        return self._item 
    def add_product(self,product):
        self._item.append(product)
        print("Product added to your cart.")
    def remove_product(self,product):
        del_item=None
        for item in self._item:
            if item==product:
                del_item=item
        if del_item==None:
            print ("The requested item is not available in the cart.")
        else:
            self._item.remove(del_item)
            print("The product has been removed from your cart.")
    def calculate_total(self):
        total_price=0
        for item in self._item:
            total_price+=item.price
        return total_price
book = PhysicalProduct(name="کتاب آموزش پایتون", price=50, weight=0.8)
laptop = PhysicalProduct(name="لپتاپ گیمینگ", price=1500, weight=2.5)
music = DigitalProduct(name="آلبوم موسیقی", price=10, download_link="http://example.com/album.zip")
software = DigitalProduct(name="لایسنس نرم‌افزار", price=75, download_link="http://example.com/license-key")
my_cart=Cart()
my_cart.add_product(book)
my_cart.add_product(laptop)
my_cart.add_product(music)
my_cart.add_product(software)
total_price=my_cart.calculate_total()
print(f"Your cart is ${total_price}.")
my_cart.remove_product(book)
total_price=my_cart.calculate_total()
print(f"Your cart is ${total_price}.")
