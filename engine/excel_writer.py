from pathlib import Path
from openpyxl import load_workbook
from engine.ranking import Ranking

class ExcelWriter:

    def __init__(self, template):
        self.template = template

    def write(self, hasil, output, bulan):

        output = Path(output)

        output.parent.mkdir(parents=True, exist_ok=True)

        wb = load_workbook(self.template)

        if str(bulan) not in wb.sheetnames:
            raise Exception(f"Sheet {bulan} tidak ditemukan")

        ws = wb[str(bulan)]

        start_row = 47

        for i, item in enumerate(hasil):

            r = start_row + i

            ws[f"A{r}"] = item["nomor"]
            ws[f"B{r}"] = item["nama"]

            umur = item["umur"]

            ws[f"C{r}"] = umur.get("<1", 0)
            ws[f"D{r}"] = umur.get("1-4", 0)
            ws[f"E{r}"] = umur.get("5-9", 0)
            ws[f"F{r}"] = umur.get("10-14", 0)
            ws[f"G{r}"] = umur.get("15-19", 0)
            ws[f"H{r}"] = umur.get("20-44", 0)
            ws[f"I{r}"] = umur.get("45-54", 0)
            ws[f"J{r}"] = umur.get("55-59", 0)
            ws[f"K{r}"] = umur.get("60-69", 0)
            ws[f"L{r}"] = umur.get("70+", 0)

            ws[f"M{r}"] = item["baru_l"]
            ws[f"N{r}"] = item["baru_p"]
            ws[f"O{r}"] = item["jumlah_baru"]

            ws[f"P{r}"] = item["lama_l"]
            ws[f"Q{r}"] = item["lama_p"]
            ws[f"R{r}"] = item["jumlah_lama"]

            ws[f"S{r}"] = item["total"]
        
        ranking = Ranking.top10(hasil)
        self.write_top10(
            ws,
            ranking
        )

        wb.save(output)

        print("=" * 60)
        print("Berhasil membuat :", output)
        print("=" * 60)

    def write_top10(self, ws, ranking):

        start = 132

        for i, item in enumerate(ranking):

            r = start + i

            ws[f"B{r}"] = item["nama"]

            ws[f"C{r}"] = item["total"]