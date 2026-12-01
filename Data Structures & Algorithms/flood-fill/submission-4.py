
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

while the q is not empty
add sr,sc to the q 
popleft() to remove sr,sc 
check its nieghbours and see if its correct, inbound and color
change color if correct and add neighbours to q

return images
'''


class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:



        rows, cols = len(image), len(image[0])
        originalColor = image[sr][sc]

        
        q = deque()
        q.append((sr,sc))

        if originalColor == color:
            return image

        image[sr][sc] = color

        while q:
            for _ in range(len(q)):
                r,c = q.popleft()

                for nr, nc in [(r,c+1), (r,c-1), (r+1,c), (r-1,c)]:
                    if 0<=nr<rows and 0<=nc<cols and image[nr][nc]== originalColor:
                        image[nr][nc] = color
                        q.append((nr,nc))


        return image
