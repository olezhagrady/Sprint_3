class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

    @property
    def name_items(self):
        return self.__name_items
    @property
    def number_items(self):
        return self.__number_items
    
    def add_item_to_cheque(self, name):
        try:
            if not name or len(name) > 40:
                raise ValueError
            
            if name not in self.__item_price:
                raise NameError
            
            self.name_items.append(name)
            self.__number_items += 1
        
        except ValueError:
            print('Нельзя добавить товар, если в его названии нет символов или их больше 40')   

        except NameError:
            print('Позиция отсутствует в товарном справочнике')
    
    def delete_item_from_check(self, name):
        try:
            if name not in self.__name_items:
                raise NameError
            
            self.name_items.remove(name)
            self.__number_items -= 1

        except NameError:
            print('Позиция отсутствует в чеке')    

    def check_amount(self):
        total = []

        for item in self.__name_items:
            total.append(self.__item_price[item])
            
        total_sum = sum(total)

        if self.__number_items > 10:
            return total_sum * 0.9
        
        return total_sum  

    def twenty_percent_tax_calculation(self):
        twenty_percent_tax = []
        total = []

        for item in self.name_items:
            if self.__tax_rate[item] == 20:
                twenty_percent_tax.append(item)

        for item in twenty_percent_tax:
            total.append(self.__item_price[item])

        tax_sum = sum(price * 0.2 for price in total)          

        if self.__number_items > 10:
            tax_sum *= 0.9

        return tax_sum      
    
    def ten_percent_tax_calculation(self):
        ten_percent_tax = []
        total = []

        for item in self.name_items:
            if self.__tax_rate[item] == 10:
                ten_percent_tax.append(item)

        for item in ten_percent_tax:
            total.append(self.__item_price[item])  

        tax_sum = sum(price * 0.1 for price in total)    

        if self.__number_items > 10:
            tax_sum *= 0.9

        return tax_sum    

    def total_tax(self):
        return (self.twenty_percent_tax_calculation() + 
                self.ten_percent_tax_calculation()
                )
    
    @staticmethod
    def get_telephone_number(telephone_number):
        number = str(telephone_number)

        try:
            int(number)
        except ValueError:
            raise ValueError('Необходимо ввести цифры')

        if len(number) != 10:
            raise ValueError('Необходимо ввести 10 цифр после "+7"')

        return f'+7{number}'