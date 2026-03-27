class Solution:
    def areSimilar(self, mat, k):
        m = len(mat)
        n = len(mat[0])
        
        k = k % n  # reduce rotations
        
        for i in range(m):
            for j in range(n):
                if i % 2 == 0:  # even row → left shift
                    if mat[i][j] != mat[i][(j + k) % n]:
                        return False
                else:  # odd row → right shift
                    if mat[i][j] != mat[i][(j - k + n) % n]:
                        return False
        
        return True