from collections import Counter


class Ranking:

    @staticmethod
    def top10(hasil):

        data = sorted(
            hasil,
            key=lambda x: x["total"],
            reverse=True
        )

        return data[:10]