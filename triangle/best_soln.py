
class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:
        for level in range(len(triangle)-1,0,-1):
            l1=triangle[level]
            l2=triangle[level-1]
            for index in range(len(l2)):
                l2[index]=min(l2[index]+l1[index],l2[index]+l1[index+1])

        return triangle[0][0]

