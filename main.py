# (1) Phân tích Thiết kế Hệ thống (System Design Document)
# 1. Abstract Base Class (Equipment)

# Đóng vai trò là hợp đồng (contract) bắt buộc cho toàn bộ hệ thống trang bị.
# @abstractmethod trên calculate_total_damage() đảm bảo mọi subclass phải triển khai phương thức này.
# Lợi ích: Khi lập trình viên sau tạo lớp Bow hoặc Staff, nếu quên ghi đè phương thức → lỗi ngay tại lúc khởi tạo (TypeError: Can't instantiate abstract class...), giúp Fail Fast và tránh bug runtime.

# 2. Multiple Inheritance & MRO

# MagicSword(Weapon, MagicMixin)
# MRO: MagicSword → Weapon → MagicMixin → Equipment → ABC → object
# __init__ được viết explicit (Weapon.__init__ + MagicMixin.__init__) để đảm bảo tất cả thuộc tính (base_damage, upgrade_level, magic_power) đều được khởi tạo đúng, tránh lỗi thiếu attribute.

# 3. Polymorphism

# Chức năng 1 (view_inventory): Duyệt danh sách inventory và gọi item.calculate_total_damage() thống nhất.
# Hệ thống không cần biết item là Weapon hay MagicSword → thể hiện rõ Duck Typing + Polymorphism.
# def __add__(self, other):
#     if not isinstance(other, Equipment):
#         raise TypeError("Chỉ có thể dung hợp giữa các trang bị!")
#     new_name = f"Fusion({self.name} + {other.name})"
#     new_base = self.base_damage + getattr(other, 'base_damage', 0)
#     new_upgrade = self.upgrade_level + getattr(other, 'upgrade_level', 0)
#     return Weapon(new_name, new_base, new_upgrade)

from abc import ABC, abstractmethod

# =============================================
# HỆ THỐNG RÈN ĐÚC VŨ KHÍ - RIKKEI STUDIOS
# =============================================

class Equipment(ABC):
    @abstractmethod
    def calculate_total_damage(self):
        pass

    def __str__(self):
        damage = self.calculate_total_damage()
        return f"{self.name} | Loại: {self.__class__.__name__} | Sát thương: {damage}"


class Weapon(Equipment):
    def __init__(self, name: str, base_damage: int, upgrade_level: int = 0):
        if base_damage <= 0:
            raise ValueError("Sát thương gốc phải lớn hơn 0!")
        if upgrade_level < 0:
            raise ValueError("Cấp cường hóa phải lớn hơn hoặc bằng 0!")
        self.name = name.strip().title()
        self.base_damage = base_damage
        self.upgrade_level = upgrade_level

    def calculate_total_damage(self):
        return self.base_damage + (self.upgrade_level * 10)

    def __gt__(self, other):
        if not isinstance(other, Equipment):
            raise TypeError("Chỉ có thể so sánh giữa các trang bị!")
        return self.calculate_total_damage() > other.calculate_total_damage()

    def __add__(self, other):
        if not isinstance(other, Equipment):
            raise TypeError("Chỉ có thể dung hợp giữa các trang bị!")
        new_name = f"Fusion({self.name} + {other.name})"
        new_base_damage = getattr(self, 'base_damage', 0) + getattr(other, 'base_damage', 0)
        new_upgrade = self.upgrade_level + getattr(other, 'upgrade_level', 0)
        return Weapon(new_name, new_base_damage, new_upgrade)


class MagicMixin:
    def __init__(self, magic_power: int = 0):
        if magic_power < 0:
            raise ValueError("Sức mạnh phép thuật phải lớn hơn hoặc bằng 0!")
        self.magic_power = magic_power

    def cast_glow(self):
        print(f"✨ {self.name} phát sáng với sức mạnh phép thuật {self.magic_power}!")


class MagicSword(Weapon, MagicMixin):
    def __init__(self, name: str, base_damage: int, upgrade_level: int, magic_power: int):
        Weapon.__init__(self, name, base_damage, upgrade_level)
        MagicMixin.__init__(self, magic_power)

    def calculate_total_damage(self):
        physical = self.base_damage + (self.upgrade_level * 10)
        return physical + self.magic_power


# ====================== MAIN PROGRAM ======================
inventory: list[Equipment] = []

def show_menu():
    print("\n===== LÒ RÈN VŨ KHÍ RIKKEI STUDIOS ===================")
    print("1. Xem kho vũ khí & Sát thương tổng")
    print("2. Rèn Vũ khí Vật lý (Tạo Weapon)")
    print("3. Rèn Kiếm Ma Thuật (Tạo MagicSword)")
    print("4. Thẩm định vũ khí (So sánh lớn hơn)")
    print("5. Dung hợp vũ khí (Cộng dồn cấp độ)")
    print("6. Thoát game")
    print("======================================================")

def view_inventory():
    print("\n--- KHO VŨ KHÍ CỦA NGƯỜI CHƠI ---")
    if not inventory:
        print("Kho vũ khí hiện đang trống.")
        print("Vui lòng rèn vũ khí bằng Chức năng 2 hoặc 3.")
        return
    print("STT   | Tên vũ khí                    | Loại         | Cấp   | Sát thương tổng")
    print("-" * 80)
    for i, item in enumerate(inventory, 1):
        damage = item.calculate_total_damage()
        item_type = "MagicSword" if isinstance(item, MagicSword) else "Weapon"
        print(f"{i:<5} | {item.name:<29} | {item_type:<12} | {item.upgrade_level:<5} | {damage}")

def forge_weapon():
    print("\n--- RÈN VŨ KHÍ VẬT LÝ ---")
    name = input("Nhập tên vũ khí: ").strip()
    try:
        base_damage = int(input("Nhập sát thương gốc: "))
        upgrade_level = int(input("Nhập cấp cường hóa: "))
        weapon = Weapon(name, base_damage, upgrade_level)
        inventory.append(weapon)
        print(">> Rèn vũ khí vật lý thành công!")
        print(f"Tên vũ khí: {weapon.name}")
        print(f"Loại: Weapon")
        print(f"Cấp cường hóa: {weapon.upgrade_level}")
        print(f"Sát thương tổng: {weapon.calculate_total_damage()}")
    except ValueError as e:
        print(e)

def forge_magic_sword():
    print("\n--- RÈN KIẾM MA THUẬT ---")
    name = input("Nhập tên kiếm ma thuật: ").strip()
    try:
        base_damage = int(input("Nhập sát thương gốc: "))
        upgrade_level = int(input("Nhập cấp cường hóa: "))
        magic_power = int(input("Nhập sức mạnh phép thuật: "))
        sword = MagicSword(name, base_damage, upgrade_level, magic_power)
        inventory.append(sword)
        print(">> Rèn kiếm ma thuật thành công!")
        print(f"Tên vũ khí: {sword.name}")
        print(f"Loại: MagicSword")
        print(f"Cấp cường hóa: {sword.upgrade_level}")
        print(f"Sát thương gốc: {sword.base_damage}")
        print(f"Sức mạnh phép thuật: {sword.magic_power}")
        print(f"Sát thương tổng: {sword.calculate_total_damage()}")
    except ValueError as e:
        print(e)

def appraise_weapons():
    print("\n--- THẨM ĐỊNH VŨ KHÍ ---")
    if len(inventory) < 2:
        print("Cần ít nhất 2 vũ khí trong kho để thẩm định!")
        return
    w1 = inventory[0]
    w2 = inventory[1]
    print(f"Vũ khí thứ nhất:\n{w1}")
    print(f"\nVũ khí thứ hai:\n{w2}")
    if w1 > w2:
        print(f"\nKết quả: {w1.name} mạnh hơn {w2.name}.")
    elif w2 > w1:
        print(f"\nKết quả: {w2.name} mạnh hơn {w1.name}.")
    else:
        print("\nKết quả: Hai vũ khí có sức mạnh ngang nhau.")

def fuse_weapons():
    print("\n--- DUNG HỢP VŨ KHÍ ---")
    if len(inventory) < 2:
        print("Cần ít nhất 2 vũ khí trong kho để dung hợp!")
        return
    print("Đang dung hợp 2 vũ khí đầu tiên trong kho...")
    w1 = inventory[0]
    w2 = inventory[1]
    print(f"Vũ khí 1: {w1.name} | Cấp: {w1.upgrade_level} | Sát thương: {w1.calculate_total_damage()}")
    print(f"Vũ khí 2: {w2.name} | Cấp: {w2.upgrade_level} | Sát thương: {w2.calculate_total_damage()}")
    new_weapon = w1 + w2
    print("\n>> Dung hợp vũ khí thành công!")
    print(f"Đã xóa khỏi kho: {w1.name}")
    print(f"Đã xóa khỏi kho: {w2.name}")
    inventory.pop(0)
    inventory.pop(0)
    inventory.append(new_weapon)
    print(f"\nVũ khí mới: {new_weapon.name}")
    print(f"Loại: Weapon")
    print(f"Cấp cường hóa: {new_weapon.upgrade_level}")
    print(f"Sát thương tổng: {new_weapon.calculate_total_damage()}")


# ====================== CHẠY CHƯƠNG TRÌNH ======================
if __name__ == "__main__":
    print("Chào mừng đến với Lò Rèn Rikkei Studios!")
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()
        if choice == "1":
            view_inventory()
        elif choice == "2":
            forge_weapon()
        elif choice == "3":
            forge_magic_sword()
        elif choice == "4":
            appraise_weapons()
        elif choice == "5":
            fuse_weapons()
        elif choice == "6":
            print("Thoát Lò Rèn. Hẹn gặp lại Anh hùng!")
            break
        else:
            print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1-6.")