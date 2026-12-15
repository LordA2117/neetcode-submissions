class Solution:
    def simplifyPath(self, path: str) -> str:
        import os
        return os.path.normpath(path)
        