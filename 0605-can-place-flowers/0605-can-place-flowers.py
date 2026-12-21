class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        # l = len(flowerbed)
        # i = 0
        # j = 1
        # k = 2
        # count = 0

        # while k < l:
        #     if flowerbed[i] == 0 and flowerbed[j] == 0 and flowerbed[k] == 0:
        #         flowerbed[j] = 1
        #         count += 1
        #         i = k
        #         j = i + 1
        #         k = j + 1
        #     else:
        #         i += 1
        #         j += 1
        #         k += 1

        #     if count >= n:
        #         return True

        # return count >= n
            
        # for i in range(l):
        #     if flowerbed[i] == 0:
        #         if flowerbed[i+1]==0:
        #             flowerbed[i]=1
        #             n-=1
        #     elif flowerbed[i]==1 and i+2 <= l:
        #         if flowerbed[i+1]==0 and flowerbed[i+2]==0:
        #             flowerbed[i+2]=1
        #             n-=1
        #     if n==0:
        #         return True
        # return False

        l = len(flowerbed)
        count = 0

        if n == 0:
            return True

        for i in range(l):
            if flowerbed[i] == 0:
                left = (i == 0 or flowerbed[i-1] == 0)
                right = (i == l-1 or flowerbed[i+1] == 0)

                if left and right:
                    flowerbed[i] = 1
                    count += 1

            if count >= n:
                return True

        return False
        


        