class Customer:
    def __init__(self, name, phone, email, address):
        self.name = name
        self.phone = phone
        self.email = email
        self.address = address
    
    def update_customer_info(self, type, content):
        type = type.lower().strip()
        match type:
            case 'name':
                self.name = content
            case 'phone':
                self.phone = content
            case 'email':
                self.email = content
            case 'address':
                self.address = content
            case _:
                print('Please enter valid choice.')
    
    def show_customer_info(self):
        return f"Customer name: {self.name}\nPhone: {self.phone}\nEmail: {self.email}\nAddress: {self.address}"


# Test
if __name__ == "__main__":
    test = Customer("bill", "123", "test@gmail.com", "oceanPark")
    test.update_customer_info('NAME      ', 'BILL')
    print(test.show_customer_info())