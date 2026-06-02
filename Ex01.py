'''
1. GE000 chen vao o vi tri index 0, cac element con lai dich sang ben phai

2. gan delivery_orders sua GE001 thay vi GE002

3. index 2

4 remove() nhan value de xoa, khong phai index

5 remove() nhan value de xoa

6 delivery_orders.remove("GE003-CANCEL")

7 pop() xoa va tra ve phan tu cuoi cung  cua danh sach

8 transferred_order chua duoc gan gia tri. delivery_orders.pop() duoc goi nhung khong co bien hung

9 transferred_order = delivery_orders.pop()
'''


delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

delivery_orders.append("GE004")

delivery_orders.insert(0, "GE000")

delivery_orders = "GE002-UPDATED"

delivery_orders.remove("GE003-CANCEL")

transferred_order = delivery_orders.pop()

print("Danh sach don hang con lai:", delivery_orders)
print("Don hang duoc ban giao:", transferred_order)