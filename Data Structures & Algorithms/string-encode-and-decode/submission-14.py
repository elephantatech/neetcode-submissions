class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = []
        for s in strs:
            l = len(s)
            encoded.append(f"{l}#{s}")
        return "".join(encoded)

    def decode(self, s: str) -> List[str]:
        
        if s == "0#":
            return [""]
        decoded = []
        curr = 0
        while curr < len(s):
            print(decoded)
            j = curr
            while s[j] != "#":
                j += 1
            l = int(s[curr:j])
            curr = j+1
            j = curr + l
            decoded.append(s[curr:j])
            curr = j
        return decoded
