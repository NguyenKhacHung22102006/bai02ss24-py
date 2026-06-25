class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        self.__points = 0
        self.points = points  # đi qua setter

    # Getter
    @property
    def points(self):
        return self.__points

    # Setter (validate dữ liệu)
    @points.setter
    def points(self, value):
        if isinstance(value, int) and value >= 0:
            self.__points = value
        else:
            print("Dữ liệu điểm không hợp lệ!")

    # Cộng điểm
    def add_points(self, amount):
        if isinstance(amount, int) and amount > 0:
            self.__points += amount
        else:
            print("Số điểm cộng không hợp lệ!")

    # Static method (utility)
    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000
    
card1 = MemberCard("Le Van C", 100)

#  Gán sai -> bị chặn
card1.points = -50
card1.points = "abc"

#  Hợp lệ
card1.add_points(50)

#  Gọi trực tiếp từ class
result = MemberCard.is_eligible_for_voucher(250000)

print(f"Khách hàng: {card1.customer_name} | Điểm hiện tại: {card1.points}")
print(f"Hóa đơn 250k có được tặng Voucher không? {result}")