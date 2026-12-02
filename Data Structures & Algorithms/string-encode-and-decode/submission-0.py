class Solution:

    def encode(self, strs: List[str]) -> str:
        encodedString = ""

        for word in strs:
            encodedString += f"{len(word)}#{word}"

        return encodedString

    def decode(self, s: str) -> List[str]:
        decodedList = []

        i, j = 0, 0

        while i < len(s):
            if s[j] != '#':
                j += 1
                continue

            length = int(s[i:j])
            word = s[j+1:j+1+length]
            decodedList.append(word)
            i = j+1+length
            j = i+1


        return decodedList