class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        output = {}
        #use a dict to make working with the list easier

        for string in strs:
            sorted_text = "".join(sorted(string))
           

            if sorted_text in output:
                output[sorted_text].append(string)
            

            else:
                output[sorted_text] = [string]
  

        return list(output.values())
        