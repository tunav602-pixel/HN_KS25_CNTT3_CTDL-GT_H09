class ArrayStack:
    """Có sẵn. Ngăn xếp cài bằng list (thêm, lấy ở cuối list)."""

    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)


class LichTiem:
    def __init__(self):
        self.ds_tiem = []              # mã tiêm chủng theo thứ tự đặt trong lịch tiêm
        self._lich_su = ArrayStack()   # các thao tác đã làm, thao tác gần nhất ở đỉnh
        self._lam_lai = ArrayStack()   # Mục 4.4: các thao tác vừa hoàn tác, chờ làm lại

    def dat_tiem(self, ma_tiem):
        self.ds_tiem.append(ma_tiem)
        self._lich_su.push(("dat", ma_tiem))
        self._lam_lai = ArrayStack()   

    def huy_tiem(self, ma_tiem):
        if ma_tiem not in self.ds_tiem:
            return False
        vi_tri = self.ds_tiem.index(ma_tiem)         
        self.ds_tiem.pop(vi_tri)
        self._lich_su.push(("huy", ma_tiem, vi_tri))  
        self._lam_lai = ArrayStack()                  
        return True

    def hoan_tac(self):
        if self._lich_su.is_empty():                
            return None
        doi_tuong = self._lich_su.pop()
        thao_tac = doi_tuong[0]
        ma_tiem = doi_tuong[1]

        if thao_tac == "dat":
            self.ds_tiem.pop()                        
        elif thao_tac == "huy":
            vi_tri = doi_tuong[2]
            self.ds_tiem.insert(vi_tri, ma_tiem)      

        self._lam_lai.push(doi_tuong)                 
        return ma_tiem

    def lam_lai(self):
        if self._lam_lai.is_empty():                  
            return None
        doi_tuong = self._lam_lai.pop()
        thao_tac = doi_tuong[0]
        ma_tiem = doi_tuong[1]

        if thao_tac == "dat":
            self.ds_tiem.append(ma_tiem)             
        elif thao_tac == "huy":
            vi_tri = doi_tuong[2]
            self.ds_tiem.pop(vi_tri)                

        self._lich_su.push(doi_tuong)                 
        return ma_tiem