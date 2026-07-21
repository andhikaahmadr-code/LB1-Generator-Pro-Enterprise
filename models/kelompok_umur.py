from dataclasses import dataclass


@dataclass
class KelompokUmur:

    umur_0_7_hari: int = 0
    umur_8_28_hari: int = 0
    umur_kurang_1: int = 0
    umur_1_4: int = 0
    umur_5_9: int = 0
    umur_10_14: int = 0
    umur_15_19: int = 0
    umur_20_44: int = 0
    umur_45_59: int = 0
    umur_60_plus: int = 0

    def tambah(self, kategori):

        if kategori == "0_7":
            self.umur_0_7_hari += 1

        elif kategori == "8_28":
            self.umur_8_28_hari += 1

        elif kategori == "LT1":
            self.umur_kurang_1 += 1

        elif kategori == "1_4":
            self.umur_1_4 += 1

        elif kategori == "5_9":
            self.umur_5_9 += 1

        elif kategori == "10_14":
            self.umur_10_14 += 1

        elif kategori == "15_19":
            self.umur_15_19 += 1

        elif kategori == "20_44":
            self.umur_20_44 += 1

        elif kategori == "45_59":
            self.umur_45_59 += 1

        elif kategori == "GT59":
            self.umur_60_plus += 1