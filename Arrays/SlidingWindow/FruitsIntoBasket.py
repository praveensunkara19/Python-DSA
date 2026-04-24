'''Example 1:

Input: fruits = [1,2,1]
Output: 3
Explanation: We can pick from all 3 trees.
Example 2:

Input: fruits = [0,1,2,2]
Output: 3
Explanation: We can pick from trees [1,2,2].
If we had started at the first tree, we would only pick from trees [0,1].
Example 3:

Input: fruits = [1,2,3,2,2]
Output: 4
Explanation: We can pick from trees [2,3,2,2].
If we had started at the first tree, we would only pick from trees [1,2].
'''
class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        basket1, basket2 = 0, 0 
        trees = 0
        maxTrees = 0
        for i in fruits:
            if basket1 == 0:
                basket1 = i
                trees+=1

            elif basket2 == 0:
                basket2 = i
                trees+=1

            elif basket1 == i or basket2 == i:
                trees+=1

            else:
                basket1 = i
                basket2 = 0
                trees = 1

            maxTrees = max(trees, maxTrees)

        return trees

           

fruits = [1,2,3,2,2]
res = Solution().totalFruit(fruits)
print(res)


