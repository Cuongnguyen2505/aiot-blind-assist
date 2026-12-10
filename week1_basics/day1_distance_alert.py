print("=== HE THONG CANH BAO VAT CAN (MO PHONG) ===")
print("Go 'q' de tat chuong trinh.\n")

danger_count = 0  # Bien dem so lan vat can o muc nguy hiem (< 0.5m)

while True:
    user_input = input("Khoang cach cam bien do duoc (m): ")

    # 1. Kiem tra lenh thoat va in tong ket
    if user_input.lower() == "q":
        print(f"\nDa tat he thong. Tong so lan canh bao nguy hiem: {danger_count}")
        break

    # 2. Chuyen chuoi thanh so thuc (bat loi neu go nham chu)
    try:
        distance = float(user_input)
    except ValueError:
        print("Loi: Vui long nhap mot con so hop le!\n")
        continue

    # 3. Kiem tra gia tri am
    if distance < 0:
        print("Du lieu cam bien khong hop le!\n")
        continue

    # 4. Phan loai muc do canh bao
    if distance < 0.5:
        danger_count += 1
        if distance < 0.15:
            print("CANH BAO VA CHAM TUC THI!")
        print(f"[MUC 3 - RUNG MANH] Nguy hiem! Vat can ngay truoc mat ({distance}m)\n")
    elif distance <= 1.5:
        print(f"[MUC 2 - RUNG NHE] Chu y co vat can phia truoc ({distance}m)\n")
    else:
        print(f"[MUC 1 - AN TOAN] Duong thoang ({distance}m)\n")




