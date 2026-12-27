class Solution:

    def encode(self, strs: List[str]) -> str:
        results = ""

        for words in strs:
            results += str(len(words))
            results += '#'
            results += words

        return results

    def decode(self, s: str) -> List[str]:
        #deklarasi variabel 
        results=[]
        i = 0
        
        #loop stringnya
        while i < len(s):
            start = i
        #skip/cari hastag 
            while s[i] != '#':
                i += 1
        #ambil angka 
            length = int(s[start:i])
        #lanjut ke next setelah hastag
            i += 1
        #ambil  katanya 
            word = s[i:i+length]
        #lanjut ke kata setelahnya
            results.append(word)

            i = i + length

        return results






















            

