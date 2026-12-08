# class Solution:
#     def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
#         res=[]
#         visited = set()
#         for i , val in enumerate(strs):
#             temp_res=[]
#             key = tuple(sorted(val))
#             if key in visited:
#                 continue
#             temp_res = [val]
#             visited.add(key)    
#             for j in range(i+1,len(strs)):
#                 if key ==tuple(sorted(strs[j])):
#                     temp_res.append(strs[j])
#             res.append(temp_res)   
#         return res    

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        res = {}
        
        for word in strs:
            key = tuple(sorted(word))
            if key not in res:
                res[key]=[]
            res[key].append(word)
        return list(res.values())        

  

        
        # res = []
        # visited = set()
        # for i in range(len(strs)):
        #     lst =[]
        #     if (strs[i]) in visited:
        #         continue
        #     for j in range(i,len(strs)):
        #         if sorted(strs[i]) == sorted(strs[j]):
        #             lst.append(strs[j])
        #             visited.add((strs[j]))
        #     res.append(lst)  
        # return res          

