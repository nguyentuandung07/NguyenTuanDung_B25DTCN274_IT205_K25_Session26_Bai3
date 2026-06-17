from abc import ABC, abstractmethod

# ==========================================
# 1. THIẾT KẾ CÁC LỚP ĐỐI TƯỢNG
# ==========================================

class Champion(ABC):
    def __init__(self, champion_id, name, base_hp, base_atk):
        self.champion_id = champion_id
        self.name = name
        # Bẫy 2: Xử lý chỉ số âm hoặc bằng 0
        self.base_hp = base_hp if base_hp > 0 else 100
        self.base_atk = base_atk if base_atk > 0 else 100

    @abstractmethod
    def calculate_skill_damage(self):
        """Phương thức trừu tượng bắt buộc các lớp con phải ghi đè"""
        pass

    def get_combat_power(self):
        """Tính điểm chiến lực tổng hợp"""
        skill_dmg = self.calculate_skill_damage()
        return int(self.base_hp + (skill_dmg * 1.5))

    def __add__(self, other):
        """Nạp chồng toán tử + để cộng điểm chiến lực"""
        if isinstance(other, Champion):
            return self.get_combat_power() + other.get_combat_power()
        elif isinstance(other, (int, float)):
            return self.get_combat_power() + other
        return NotImplemented

    # Phục vụ cho hàm sum() của Python (khi bắt đầu cộng từ 0)
    __radd__ = __add__ 

    def __gt__(self, other):
        """Nạp chồng toán tử > để so sánh điểm chiến lực"""
        if isinstance(other, Champion):
            return self.get_combat_power() > other.get_combat_power()
        return NotImplemented

class Warrior(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk, shield_bonus):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus = shield_bonus

    def calculate_skill_damage(self):
        return (self.base_atk * 2) + self.shield_bonus

class Mage(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk, ability_power):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = ability_power

    def calculate_skill_damage(self):
        return self.base_atk * self.ability_power

# ==========================================
# 2. HỆ THỐNG QUẢN LÝ (MANAGER)
# ==========================================

class AutoBattlerManager:
    def __init__(self):
        # Dictionary quản lý tướng (Key: champion_id, Value: Champion object)
        self.champion_pool = {}
        self._initialize_default_pool()

    def _initialize_default_pool(self):
        """Khởi tạo bể tướng mặc định"""
        c1 = Warrior("WAR01", "Rikkei Knight", 1200, 300, 150)
        c2 = Warrior("WAR02", "Steel Guardian", 1500, 250, 200)
        c3 = Mage("MAG01", "Rikkei Wizard", 800, 500, 2.0) # Sử dụng 2.0 AP để mô phỏng
        
        self.champion_pool[c1.champion_id] = c1
        self.champion_pool[c2.champion_id] = c2
        self.champion_pool[c3.champion_id] = c3

    def show_champion_pool(self):
        """Chức năng 1: Hiển thị bể tướng"""
        print("\n--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---")
        print(f"{'Mã':<7} | {'Tên tướng':<20} | {'Hệ':<8} | {'HP':<5} | {'ATK':<5} | {'Chỉ số riêng':<18} | {'Chiến lực'}")
        print("-" * 85)
        for champ in self.champion_pool.values():
            sys_class = champ.__class__.__name__
            special_stat = f"Armor: {champ.shield_bonus}" if isinstance(champ, Warrior) else f"AP: {champ.ability_power}"
            print(f"{champ.champion_id:<7} | {champ.name:<20} | {sys_class:<8} | {champ.base_hp:<5} | {champ.base_atk:<5} | {special_stat:<18} | {champ.get_combat_power()}")
        print("-" * 85)

    def add_champion(self):
        """Chức năng 2: Thêm quân cờ mới"""
        print("\n--- THÊM TƯỚNG MỚI ---")
        sys_type = input("Chọn Hệ (1 - Warrior, 2 - Mage): ").strip()
        if sys_type not in ['1', '2']:
            print("Lựa chọn không hợp lệ!")
            return

        champ_id = input("Nhập mã tướng: ").strip().upper()
        # Bẫy 4: Trùng mã tướng
        if champ_id in self.champion_pool:
            print(f"Lỗi: Mã tướng {champ_id} đã tồn tại trong hệ thống!")
            return

        name = input("Nhập tên tướng: ").strip()
        
        try:
            hp = int(input("Nhập HP: "))
            atk = int(input("Nhập ATK: "))
            
            if sys_type == '1':
                shield = int(input("Nhập Armor (Shield Bonus): "))
                new_champ = Warrior(champ_id, name, hp, atk, shield)
                sys_name = "Warrior"
            else:
                ap = float(input("Nhập Ability Power (Hệ số phép, vd: 1.5): "))
                new_champ = Mage(champ_id, name, hp, atk, ap)
                sys_name = "Mage"

            self.champion_pool[champ_id] = new_champ
            print(f"\nThêm tướng {sys_name} thành công!")
            print(f"Mã: {champ_id} | Tên: {name} | Chiến lực: {new_champ.get_combat_power()}")
            
        except ValueError:
            print("Lỗi: Các chỉ số HP, ATK, Armor, AP phải là số!")

    def compare_champions(self):
        """Chức năng 3: So sánh 2 quân cờ"""
        print("\n--- SO SÁNH SỨC MẠNH 2 QUÂN CỜ ---")
        id1 = input("Nhập mã tướng thứ nhất: ").strip().upper()
        id2 = input("Nhập mã tướng thứ hai: ").strip().upper()

        # Bẫy 3: Mã tướng không tồn tại (cảnh báo và thoát hàm, không crash)
        if id1 not in self.champion_pool:
            print(f"Mã tướng {id1} không hợp lệ, bỏ qua!")
            return
        if id2 not in self.champion_pool:
            print(f"Mã tướng {id2} không hợp lệ, bỏ qua!")
            return

        c1 = self.champion_pool[id1]
        c2 = self.champion_pool[id2]

        print("Thông tin so sánh:")
        print(f"{c1.champion_id} - {c1.name} | Hệ: {c1.__class__.__name__:<7} | Chiến lực: {c1.get_combat_power()}")
        print(f"{c2.champion_id} - {c2.name} | Hệ: {c2.__class__.__name__:<7} | Chiến lực: {c2.get_combat_power()}")

        print("Kết quả: ", end="")
        if c1 > c2:
            print(f"{c1.champion_id} - {c1.name} mạnh hơn {c2.champion_id} - {c2.name}.")
        elif c2 > c1:
            print(f"{c2.champion_id} - {c2.name} mạnh hơn {c1.champion_id} - {c1.name}.")
        else:
            print("Hai quân cờ có sức mạnh ngang nhau.")

    def calculate_team_power(self):
        """Chức năng 4: Tính tổng chiến lực Đội Hình Ra Sân"""
        print("\n--- TÍNH TỔNG CHIẾN LỰC ĐỘI HÌNH RA SÂN ---")
        input_str = input("Nhập danh sách mã tướng, cách nhau bằng dấu phẩy: ")
        
        # Xử lý chuỗi nhập vào
        id_list = [cid.strip().upper() for cid in input_str.split(',')]
        team = []
        
        print("Danh sách đội hình:")
        count = 1
        for cid in id_list:
            if cid in self.champion_pool:
                champ = self.champion_pool[cid]
                team.append(champ)
                print(f"{count}. {champ.champion_id} - {champ.name} | Chiến lực: {champ.get_combat_power()}")
                count += 1
            else:
                # Bẫy 3: Bỏ qua tướng không hợp lệ
                print(f"-> Mã tướng {cid} không hợp lệ, bỏ qua!")

        if team:
            # Sử dụng toán tử + thông qua hàm sum() nhờ __add__ và __radd__
            total_power = sum(team)
            print(f"Tổng chiến lực đội hình: {total_power}")
        else:
            print("Không có quân cờ hợp lệ nào trong đội hình.")

    def run(self):
        """Vòng lặp menu chính"""
        while True:
            print("\n" + "="*40)
            print("RIKKEI RPG - AUTO-BATTLER MANAGER")
            print("="*40)
            print("1. Hiển thị bể tướng hiện có")
            print("2. Thêm quân cờ mới")
            print("3. So sánh 2 quân cờ")
            print("4. Tính tổng chiến lực Đội Hình Ra Sân")
            print("5. Thoát chương trình")
            
            choice = input("Chọn chức năng (1-5): ").strip()
            
            if choice == '1':
                self.show_champion_pool()
            elif choice == '2':
                self.add_champion()
            elif choice == '3':
                self.compare_champions()
            elif choice == '4':
                self.calculate_team_power()
            elif choice == '5':
                print("Cảm ơn bạn đã sử dụng Rikkei RPG - Auto-Battler Manager!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng thử lại!")

# ==========================================
# 3. THỰC THI CHƯƠNG TRÌNH
# ==========================================
if __name__ == "__main__":
    # Bẫy 1: Chứng minh không thể khởi tạo lớp trừu tượng
    # try:
    #     error_champ = Champion("ERR", "Bug", 100, 100)
    # except TypeError as e:
    #     print(f"Lỗi khởi tạo: {e}")

    app = AutoBattlerManager()
    app.run()