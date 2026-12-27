class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #variabel untuk dictionary
        count = {}
        #dari variabel dictionary tadi nambah 1 angka per key value
        for num in nums:
            count[num] = 1 + count.get(num,0)
        #masukin dictionary ke dalam list of list
        arr = []
        for num, hmt in count.items():
            #memasukkannya menggunakan frekuensi dulu untuk nanti di sorting
            arr.append([hmt, num])
        #melakukan sorting
        arr.sort()
        #variabel baru untuk result
        res = []
        #loop sebanyak k 
        while len(res) < k:
            #memunculkan result ke variabel dengan pop, bagian paling kanan, tapi hanya mengambil angka aja BUKAN FREKUENSI
            res.append(arr.pop()[1])
        return res




















    


        