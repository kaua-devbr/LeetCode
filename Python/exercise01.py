class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        value = {}
        for i, n in enumerate(nums):
            diff = target - n
            if diff in value:
                return [value[diff], i]
            value[n] = i
        


solucao = Solution()
resultado = solucao.twoSum([2, 7, 11, 15], 27)
print(resultado)

steps = """""
------------------------
    
    value = {}
    
    diff = 27 - 2
    diff = 25
    25 in value? - no
    value[2] = 0

-----------------------

    value = {2: 0}
    diff = 27 - 7
    diff = 20
    20 in value - no
    value[7] = 1
----------------------
    value = {2: 0, 7: 1}
    diff = 27 - 11
    diff = 16
    16 in value - no
    value[11] = 2

------------------------
    value = {2: 0, 7: 1, 11: 2}
    diff = 27 - 13
    diff = 14
    14 in value = no
    value[13] = 3

    
    Return = None - It`s not possible get target 27 with this nums
"""