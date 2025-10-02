class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:
        indexes=[0]
        sum_values=[triangle[0][0]]
        for level in range(1,len(triangle)):
            e1,e2=sum_values,triangle[level]
            sum_values=[]
            new_indexes = []
            for i,ind in enumerate(indexes):
                new_indexes.append(ind)
                sum_values.append(e1[i]+e2[ind])
                new_indexes.append(ind+1)
                sum_values.append(e1[i]+e2[ind+1])
            indexes=new_indexes[:]
        return min(sum_values)