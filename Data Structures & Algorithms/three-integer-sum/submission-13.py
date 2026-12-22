class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # 1. Urutkan array dari kecil ke besar
        nums.sort()

        # 2. Tempat menyimpan semua triplet yang jumlahnya 0
        result = []

        # 3. Memilih angka pertama dalam triplet
        for i in range(len(nums)-2):

            # 4. Skip angka pertama yang duplikat
            if i > 0 and nums[i] == nums[i-1]:
                continue

            # 5. Menentukan pointer kiri dan kanan
            left = i + 1
            right = len(nums) - 1

            # 6. Mencari dua angka lain selama pointer belum berpapasan
            while left < right:

                # 7. Menjumlahkan ketiga angka
                    total = nums[i]+nums[left]+nums[right]

                # 8. Jika jumlahnya 0, simpan triplet
                    if total == 0:
                        result.append([nums[i],nums[left],nums[right]])

                    # 9. Geser kedua pointer untuk mencari pasangan baru
                        left += 1
                        right -= 1

                    # 10. Skip duplikat di pointer kiri
                        while left < right and nums[left] == nums[left-1]:
                            left += 1
                    # 11. Skip duplikat di pointer kanan
                        while left < right and nums[right] == nums[right+1]:
                            right -= 1

                # 12. Jika jumlah negatif, angka kiri terlalu kecil
                    elif  total < 0:
                        left += 1

                # 13. Jika jumlah positif, angka kanan terlalu besar
                    else:
                        right -= 1

        # 14. Mengembalikan semua triplet yang ditemukan
        return result


        

