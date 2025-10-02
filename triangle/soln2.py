from copy import deepcopy


class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:
        indexes={0:[triangle[0][0]]}
        global_min_value=triangle[0][0]
        for level in range(1,len(triangle)):
            e2=triangle[level]
            level_min_value=1e100
            new_indexes = dict()
            for i,ind in enumerate(indexes):
                for e1 in indexes[ind]:
                    if ind not in new_indexes:
                        new_indexes[ind]=[] 
                    t1=e1+e2[ind]
                    new_indexes[ind].append(t1)
                    level_min_value = min(t1,level_min_value)
                    if (ind+1) not in new_indexes:
                        new_indexes[ind+1]=[] 
                    t1=e1+e2[ind+1]
                    new_indexes[ind+1].append(t1)
                    level_min_value = min(t1,level_min_value)
       
            indexes=deepcopy(new_indexes)#[:]
            global_min_value = level_min_value
        return global_min_value