
class Solution:
    def decryptMessage(self, s: str) -> str:

        words = s.split()
        result = []

        for word in words:

            letters, key = word.split('#')
            key = int(key) % 26

            decrypted = ""

            for ch in letters:

                new_char = chr((ord(ch) - ord('a') - key) % 26 + ord('a'))

                decrypted += new_char

            result.append(decrypted)

        return " ".join(result)
