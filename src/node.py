class Node:
    def __init__(self, name):
        self.name = name
        # State awal: Kursi A1 masih kosong
        self.seats = {"A1": "KOSONG"} 

    def update_seat(self, seat_no, status):
        self.seats[seat_no] = status

    def __str__(self):
        return f"Node {self.name}: Kursi A1 -> {self.seats['A1']}"