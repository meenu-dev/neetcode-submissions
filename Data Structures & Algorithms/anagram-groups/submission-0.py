class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

      seen ={}

      for i in strs:
        key = "".join(sorted(i))
      
        if key not in seen:
          seen[key] = []
        seen[key].append(i)

      result_list =[]
      for ele in seen.values():
        result_list.append(ele)
        
      result_list.sort(reverse=False, key=len)
      return result_list