class Solution:
    def reverseWords(self, s: str) -> str:
        # Hilangkan spasi berlebih di awal/akhir dan split berdasarkan spasi
        words = s.strip().split()
        # Balik urutan kata
        words.reverse()
        # Gabungkan lagi dengan satu spasi
        return " ".join(words)
