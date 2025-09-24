#!/usr/bin/env python3
"""
Mini Program Daftar Belanja

Fitur:
- Tambah item (nama, qty, harga)
- Lihat daftar & total
- Edit / Hapus item
- Simpan / Muat dari file .txt (format: nama|qty|harga per baris)
"""

import os

FILENAME = "shopping_list.txt"

def add_item(items, name, qty, price):
    items.append({"name": name, "qty": qty, "price": price})

def edit_item(items, index, name=None, qty=None, price=None):
    if 0 <= index < len(items):
        if name is not None:
            items[index]["name"] = name
        if qty is not None:
            items[index]["qty"] = qty
        if price is not None:
            items[index]["price"] = price
        return True
    return False

def delete_item(items, index):
    if 0 <= index < len(items):
        items.pop(index)
        return True
    return False

def total_cost(items):
    return sum(item["qty"] * item["price"] for item in items)

def show_items(items):
    if not items:
        print("Daftar belanja kosong.")
        return
    print("No.  Nama                 Qty   Harga   Subtotal")
    print("-" * 50)
    for i, it in enumerate(items):
        subtotal = it["qty"] * it["price"]
        print(f"{i+1:2d}.  {it['name'][:18]:18s}  {it['qty']:3d}  {it['price']:7.2f}  {subtotal:8.2f}")
    print("-" * 50)
    print(f"Total: {total_cost(items):.2f}")

def save_to_file(items, filename=FILENAME):
    with open(filename, "w", encoding="utf-8") as f:
        for it in items:
            f.write(f"{it['name']}|{it['qty']}|{it['price']}\n")

def load_from_file(filename=FILENAME):
    items = []
    if not os.path.exists(filename):
        return items
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split("|")
            if len(parts) != 3:
                continue
            name, qty, price = parts
            try:
                items.append({"name": name, "qty": int(qty), "price": float(price)})
            except ValueError:
                continue
    return items

def menu():
    items = load_from_file()
    while True:
        print("\n=== Daftar Belanja Mini ===")
        print("1. Tambah item")
        print("2. Lihat daftar & total")
        print("3. Edit item")
        print("4. Hapus item")
        print("5. Simpan ke file")
        print("6. Muat dari file (reset daftar saat ini)")
        print("0. Keluar")
        choice = input("Pilih (0-6): ").strip()
        
        if choice == "1":
            name = input("Nama item: ").strip()
            qty = int(input("Jumlah (qty): ").strip())
            price = float(input("Harga per unit: ").strip())
            add_item(items, name, qty, price)
            print("Item ditambahkan.")
        elif choice == "2":
            show_items(items)
        elif choice == "3":
            show_items(items)
            idx = int(input("Nomor item yang ingin diedit: ").strip()) - 1
            if 0 <= idx < len(items):
                new_name = input(f"Nama baru (kosong = tetap: {items[idx]['name']}): ").strip()
                new_qty = input(f"Qty baru (kosong = tetap: {items[idx]['qty']}): ").strip()
                new_price = input(f"Harga baru (kosong = tetap: {items[idx]['price']}): ").strip()
                
                edit_item(
                    items,
                    idx,
                    name=new_name if new_name else None,
                    qty=int(new_qty) if new_qty else None,
                    price=float(new_price) if new_price else None
                )
                print("Item diperbarui.")
            else:
                print("Index tidak valid.")
        elif choice == "4":
            show_items(items)
            idx = int(input("Nomor item yang ingin dihapus: ").strip()) - 1
            if delete_item(items, idx):
                print("Item dihapus.")
            else:
                print("Index tidak valid.")
        elif choice == "5":
            save_to_file(items)
            print(f"Daftar tersimpan ke {FILENAME}.")
        elif choice == "6":
            items = load_from_file()
            print(f"Daftar dimuat dari {FILENAME}.")
        elif choice == "0":
            print("Keluar.")
            break
        else:
            print("Pilihan tidak dikenal.")

if __name__ == "__main__":
    menu()
