class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        out_ls = [[1]]

        for i in range(1, numRows):

            ref_ls = out_ls[i-1]   
            ls = []

            for j in range(i+1):
                if j == 0 or j == i:
                    ls.append(1)
                else:    
                    ls.append(ref_ls[j-1]+ref_ls[j])
        
            out_ls.append(ls)


        return out_ls

# Input: numRows = 5
# Output: [[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]]

res = Solution().generate(5)


print(res)

        