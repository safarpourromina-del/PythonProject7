import sqlite3
from ware_house_transaction import*

class Ware_house_Repository:
    def connect(self):
        self.connection = sqlite3.connect("./db/selling db")
        self.cursor = self.connection.cursor()

    def disconnect(self):
        self.cursor.close()
        self.connection.close()

    def save(self, Ware_house_transaction):
        self.connect()
        self.cursor.execute("insert into ware_house_transaction(id) values (?)" , [Ware_house_transaction.id])
        self.connection.commit()
        self.disconnect()

    def update(self, Ware_house_transaction):
        self.connect()
        self.cursor.execute("update orders set price = ? where id = ?" , [Ware_house_transaction.price, Ware_house_transaction.id])
        self.connection.commit()
        self.disconnect()

    def delete(self,id):
        self.connect()
        self.cursor.execute("delete from Ware_house_transaction  where id = ?", [id])
        self.connection.commit()
        self.disconnect()

    def find_all(self):
        self.connect()
        self.cursor.execute("select * from orders")
        order_items_list = [Ware_house_transaction(*order_items) for order_items in self.cursor.fetchall()]
        self.disconnect()
        return order_items_list

    def find_by_id(self, id):
        self.connect()
        self.cursor.execute("select * from orders where id = ?", [id])
        order_items_list = [Ware_house_transaction(*order_items) for order_items in self.cursor.fetchall()]
        self.disconnect()
        return order_items_list