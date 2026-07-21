from dataclasses import dataclass, field
from models.kelompok_umur import KelompokUmur


@dataclass
class LB1Row:

    nomor: int

    icd10: str

    diagnosa: str

    umur: KelompokUmur = field(default_factory=KelompokUmur)

    baru_l: int = 0
    baru_p: int = 0

    lama_l: int = 0
    lama_p: int = 0

    @property
    def jumlah_baru(self):
        return self.baru_l + self.baru_p

    @property
    def jumlah_lama(self):
        return self.lama_l + self.lama_p

    @property
    def total(self):
        return self.jumlah_baru + self.jumlah_lama