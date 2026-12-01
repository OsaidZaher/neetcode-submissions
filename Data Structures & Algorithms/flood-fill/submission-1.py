
'''
you are given an image array where image[i]-> image[i][j] which is pixel value
- you are also given 3 integers sr,sc color
- preform flood fill

change the color of starting pixel to color and preform the same operation to its adjacent neighbours in 4 directions
the operation is preformed when neigh shares same color as the original starting point b4 color change
stop when no more neighbouring of the color to update
return the modified image 


Input: image = [[1,1,1],
                [1,1,0],
                [1,0,1]], sr = 1, sc = 1, color = 2

save the value of grid[sr][sc]= originalColor
if neighbour is equal to originalColor, and is in bounds
change grid at nieghbours position to color 
run a dfs on rows+1, rows-1, cols+1, cols-1 


for every row in rows
for every column in columns
if grid[r][c] == originalColor 
dfs(r,c)

'''


class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:



        rows, cols = len(image), len(image[0])
        originalColour = image[sr][sc]

        if originalColour == color:
            return image


        def dfs(r, c):
            if r < 0 or c < 0 or r >= rows or c >= cols or image[r][c] != originalColour:
                return
            
            image[r][c] = color
            dfs(r, c+1)
            dfs(r, c-1)
            dfs(r+1, c)
            dfs(r-1, c)



        dfs(sr,sc)

        return image
        
        