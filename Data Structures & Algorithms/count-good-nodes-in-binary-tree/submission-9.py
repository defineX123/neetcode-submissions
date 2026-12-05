from collections import deque

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if not root:
            return 0

        queue = deque([(root, root.val)])  # (node, max on path so far)
        good_nodes = 0

        while queue:
            node, path_max = queue.popleft()

            if node.val >= path_max:
                good_nodes += 1

            new_max = max(path_max, node.val)

            if node.left:
                queue.append((node.left, new_max))
            if node.right:
                queue.append((node.right, new_max))

        return good_nodes