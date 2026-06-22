import csv
import os

#|==================================|
#|1. IMPLEMENTASI STRUKTUR DATA     |
#|==================================|

# Node untuk Linked List (Kendaraan yang Terparkir)
class ParkingNode:
    def __init__(self, plat_nomor, jenis_kendaraan, slot, waktu_masuk):
        self.plat_nomor = plat_nomor
        self.jenis_kendaraan = jenis_kendaraan
        self.slot = slot
        self.waktu_masuk = waktu_masuk
        self.next = None

class ParkingLinkedList:
    def __init__(self):
        self.head = None

    def insert(self, plat_nomor, jenis_kendaraan, slot, waktu_masuk):
        new_node = ParkingNode(plat_nomor, jenis_kendaraan, slot, waktu_masuk)
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node

    def delete(self, plat_nomor):
        current = self.head
        previous = None
        while current:
            if current.plat_nomor.upper() == plat_nomor.upper():
                if previous:
                    previous.next = current.next
                else:
                    self.head = current.next
                return current  # Mengembalikan node yang dihapus
            previous = current
            current = current.next
        return None

    def search(self, plat_nomor):
        # Implementasi Searching
        current = self.head
        while current:
            if current.plat_nomor.upper() == plat_nomor.upper():
                return current
            current = current.next
        return None

    def to_list(self):
        result = []
        current = self.head
        while current:
            result.append({
                'plat_nomor': current.plat_nomor,
                'jenis_kendaraan': current.jenis_kendaraan,
                'slot': current.slot,
                'waktu_masuk': current.waktu_masuk
            })
            current = current.next
        return result

# Node untuk Queue (Antrean Parkir)
class QueueNode:
    def __init__(self, plat_nomor, jenis_kendaraan):
        self.plat_nomor = plat_nomor
        self.jenis_kendaraan = jenis_kendaraan
        self.next = None

class ParkingQueue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, plat_nomor, jenis_kendaraan):
        new_node = QueueNode(plat_nomor, jenis_kendaraan)
        if not self.rear:
            self.front = self.rear = new_node
            return
        self.rear.next = new_node
        self.rear = new_node

    def dequeue(self):
        if not self.front:
            return None
        temp = self.front
        self.front = self.front.next
        if not self.front:
            self.rear = None
        return temp

    def to_list(self):
        result = []
        current = self.front
        while current:
            result.append({
                'plat_nomor': current.plat_nomor,
                'jenis_kendaraan': current.jenis_kendaraan
            })
            current = current.next
        return result

#|======================|
#|2. FUNGSI SORTING     |
#|======================|

def bubble_sort_by_slot(data_list):
    n = len(data_list)
    for i in range(n):
        for j in range(0, n-i-1):
            if int(data_list[j]['slot']) > int(data_list[j+1]['slot']):
                data_list[j], data_list[j+1] = data_list[j+1], data_list[j]
    return data_list

#|===========================================|
#|3. MANIPULASI DATABASE FLAT FILE (.CSV)    |
#|===========================================|

CSV_FILE = 'parkir.csv'

def init_csv():
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['status', 'plat_nomor', 'jenis_kendaraan', 'slot', 'waktu_masuk'])

def save_all_to_csv(linked_list, queue):
    with open(CSV_FILE, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['status', 'plat_nomor', 'jenis_kendaraan', 'slot', 'waktu_masuk'])
        
        # Simpan data terparkir (Linked List)
        current = linked_list.head
        while current:
            writer.writerow(['TERPARKIR', current.plat_nomor, current.jenis_kendaraan, current.slot, current.waktu_masuk])
            current = current.next
            
        # Simpan data antrean (Queue)
        current_q = queue.front
        while current_q:
            writer.writerow(['ANTREAN', current_q.plat_nomor, current_q.jenis_kendaraan, '-', '-'])
            current_q = current_q.next

def load_from_csv():
    init_csv()
    linked_list = ParkingLinkedList()
    queue = ParkingQueue()
    
    with open(CSV_FILE, mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row['status'] == 'TERPARKIR':
                linked_list.insert(row['plat_nomor'], row['jenis_kendaraan'], row['slot'], row['waktu_masuk'])
            elif row['status'] == 'ANTREAN':
                queue.enqueue(row['plat_nomor'], row['jenis_kendaraan'])
                
    return linked_list, queue

